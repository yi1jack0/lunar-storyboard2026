# File-Based Image Storage

Store images as JPEG files, NOT base64 strings in AsyncStorage/memory.

## Why File-Based?

- AsyncStorage has ~6MB limit
- Base64 images are ~1.3x larger than binary
- Memory pressure causes crashes on low-end devices
- File system handles large files efficiently

## Storage Utility

```typescript
// src/utils/imageStorage.ts
import * as FileSystem from 'expo-file-system';
import AsyncStorage from '@react-native-async-storage/async-storage';

const HISTORY_DIR = `${FileSystem.documentDirectory}history/`;
const INDEX_KEY = 'history_index';
const MAX_HISTORY_ITEMS = 50;
const MAX_AGE_DAYS = 30;

interface StoredGeneration {
  id: string;
  timestamp: number;
  keywords: string[];
  panelCount: number;
  controlledImageUri: string;  // file:// URI
  storyImageUri: string;       // file:// URI
  storyText: string;
}

export async function initImageStorage() {
  const dirInfo = await FileSystem.getInfoAsync(HISTORY_DIR);
  if (!dirInfo.exists) {
    await FileSystem.makeDirectoryAsync(HISTORY_DIR, { intermediates: true });
  }
}

export async function saveGeneration(
  base64Controlled: string,
  base64Story: string,
  metadata: {
    keywords: string[];
    panelCount: number;
    storyText: string;
  }
): Promise<StoredGeneration> {
  const id = `gen_${Date.now()}`;
  const timestamp = Date.now();

  const controlledPath = `${HISTORY_DIR}${id}_controlled.jpg`;
  const storyPath = `${HISTORY_DIR}${id}_story.jpg`;

  // Write images as files (not in memory)
  await Promise.all([
    FileSystem.writeAsStringAsync(controlledPath, base64Controlled, {
      encoding: FileSystem.EncodingType.Base64,
    }),
    FileSystem.writeAsStringAsync(storyPath, base64Story, {
      encoding: FileSystem.EncodingType.Base64,
    }),
  ]);

  const generation: StoredGeneration = {
    id,
    timestamp,
    controlledImageUri: controlledPath,
    storyImageUri: storyPath,
    ...metadata,
  };

  await addToIndex(generation);

  return generation;
}

export async function getGeneration(id: string): Promise<StoredGeneration | null> {
  const index = await getHistoryIndex();
  return index.find(g => g.id === id) || null;
}

export async function getHistoryIndex(): Promise<StoredGeneration[]> {
  const json = await AsyncStorage.getItem(INDEX_KEY);
  return json ? JSON.parse(json) : [];
}

async function addToIndex(generation: StoredGeneration) {
  const index = await getHistoryIndex();
  index.unshift(generation);
  
  // Enforce max items
  if (index.length > MAX_HISTORY_ITEMS) {
    const toDelete = index.slice(MAX_HISTORY_ITEMS);
    await deleteGenerations(toDelete);
    index.length = MAX_HISTORY_ITEMS;
  }
  
  await AsyncStorage.setItem(INDEX_KEY, JSON.stringify(index));
}

async function deleteGenerations(generations: StoredGeneration[]) {
  for (const gen of generations) {
    await FileSystem.deleteAsync(gen.controlledImageUri, { idempotent: true });
    await FileSystem.deleteAsync(gen.storyImageUri, { idempotent: true });
  }
}

export async function deleteGeneration(id: string) {
  const index = await getHistoryIndex();
  const gen = index.find(g => g.id === id);
  
  if (gen) {
    await FileSystem.deleteAsync(gen.controlledImageUri, { idempotent: true });
    await FileSystem.deleteAsync(gen.storyImageUri, { idempotent: true });
    
    const newIndex = index.filter(g => g.id !== id);
    await AsyncStorage.setItem(INDEX_KEY, JSON.stringify(newIndex));
  }
}
```

## Cleanup Routine (30-Day TTL)

```typescript
// src/utils/storageCleaner.ts
import { getHistoryIndex, deleteGeneration } from './imageStorage';

export async function cleanupOldGenerations() {
  const index = await getHistoryIndex();
  const cutoff = Date.now() - (MAX_AGE_DAYS * 24 * 60 * 60 * 1000);

  const toDelete = index.filter(g => g.timestamp < cutoff);
  
  for (const gen of toDelete) {
    await deleteGeneration(gen.id);
  }

  console.log(`Cleaned up ${toDelete.length} old generations`);
  return toDelete.length;
}

// Run on app launch
export async function runMaintenanceTasks() {
  await cleanupOldGenerations();
  await checkStorageUsage();
}

async function checkStorageUsage() {
  const info = await FileSystem.getInfoAsync(HISTORY_DIR);
  if (info.exists && info.size) {
    const sizeMB = info.size / (1024 * 1024);
    console.log(`History storage: ${sizeMB.toFixed(2)} MB`);
    
    // Warn if approaching limit
    if (sizeMB > 100) {
      console.warn('History storage exceeding 100MB');
    }
  }
}
```

## Display Images with expo-image

```typescript
// src/components/generator/StoryboardDisplay.tsx
import { Image } from 'expo-image';

interface Props {
  generation: StoredGeneration;
}

export function StoryboardDisplay({ generation }: Props) {
  return (
    <View>
      <Image
        source={{ uri: generation.controlledImageUri }}
        style={styles.controlledImage}
        contentFit="contain"
        transition={200}
      />
      <Image
        source={{ uri: generation.storyImageUri }}
        style={styles.storyImage}
        contentFit="contain"
        transition={200}
      />
      <Text>{generation.storyText}</Text>
    </View>
  );
}
```

## Save to Gallery

```typescript
// src/utils/sharing.ts
import * as MediaLibrary from 'expo-media-library';
import * as Sharing from 'expo-sharing';

export async function saveToGallery(fileUri: string) {
  const { status } = await MediaLibrary.requestPermissionsAsync();
  if (status !== 'granted') {
    throw new Error('Gallery permission denied');
  }
  
  await MediaLibrary.saveToLibraryAsync(fileUri);
}

export async function shareImage(fileUri: string) {
  if (await Sharing.isAvailableAsync()) {
    await Sharing.shareAsync(fileUri);
  }
}
```

## Key Points

| Do | Don't |
|----|-------|
| Store file:// URIs | Store base64 strings |
| Use expo-image with URI | Load base64 into Image |
| Index metadata in AsyncStorage | Store images in AsyncStorage |
| Clean up files on delete | Leave orphaned files |
| Run cleanup on app launch | Let storage grow unbounded |