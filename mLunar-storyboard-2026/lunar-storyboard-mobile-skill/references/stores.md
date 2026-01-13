# Zustand Store Implementations

## Credits Store (Persisted to SecureStore)

```typescript
// src/stores/creditsStore.ts
import { create } from 'zustand';
import { persist, createJSONStorage } from 'zustand/middleware';
import * as SecureStore from 'expo-secure-store';
import api from '@/services/api';

const secureStorage = {
  getItem: async (name: string) => await SecureStore.getItemAsync(name),
  setItem: async (name: string, value: string) => await SecureStore.setItemAsync(name, value),
  removeItem: async (name: string) => await SecureStore.deleteItemAsync(name),
};

interface CreditsState {
  total: number;
  paid: number;
  free: number;
  freeResetAt: string | null;
  lastFetched: number;
  isLoading: boolean;

  fetchStatus: () => Promise<void>;
  hasCredits: () => boolean;
  reset: () => void;
}

export const useCreditsStore = create<CreditsState>()(
  persist(
    (set, get) => ({
      total: 0,
      paid: 0,
      free: 0,
      freeResetAt: null,
      lastFetched: 0,
      isLoading: false,

      fetchStatus: async () => {
        set({ isLoading: true });
        try {
          const response = await api.get('/credits/status');
          set({
            total: response.data.credits.total,
            paid: response.data.credits.paid,
            free: response.data.credits.free,
            freeResetAt: response.data.credits.free_reset_at,
            lastFetched: Date.now(),
            isLoading: false,
          });
        } catch (error) {
          console.error('Failed to fetch credits:', error);
          set({ isLoading: false });
        }
      },

      hasCredits: () => get().total > 0,
      
      reset: () => set({
        total: 0,
        paid: 0,
        free: 0,
        freeResetAt: null,
        lastFetched: 0,
      }),
    }),
    {
      name: 'credits-storage',
      storage: createJSONStorage(() => secureStorage),
    }
  )
);
```

## Auth Store

```typescript
// src/stores/authStore.ts
import { create } from 'zustand';
import { persist, createJSONStorage } from 'zustand/middleware';
import * as SecureStore from 'expo-secure-store';
import { GoogleSignin } from '@react-native-google-signin/google-signin';

const secureStorage = {
  getItem: async (name: string) => await SecureStore.getItemAsync(name),
  setItem: async (name: string, value: string) => await SecureStore.setItemAsync(name, value),
  removeItem: async (name: string) => await SecureStore.deleteItemAsync(name),
};

interface User {
  id: string;
  email: string;
  name: string;
  photo: string | null;
}

interface AuthState {
  user: User | null;
  idToken: string | null;
  isAuthenticated: boolean;
  isLoading: boolean;

  signIn: () => Promise<void>;
  signOut: () => Promise<void>;
  restoreSession: () => Promise<void>;
}

export const useAuthStore = create<AuthState>()(
  persist(
    (set, get) => ({
      user: null,
      idToken: null,
      isAuthenticated: false,
      isLoading: true,

      signIn: async () => {
        set({ isLoading: true });
        try {
          await GoogleSignin.hasPlayServices();
          const userInfo = await GoogleSignin.signIn();
          const tokens = await GoogleSignin.getTokens();

          // Store ID token separately for API calls
          await SecureStore.setItemAsync('google_id_token', tokens.idToken);

          set({
            user: {
              id: userInfo.user.id,
              email: userInfo.user.email,
              name: userInfo.user.name || '',
              photo: userInfo.user.photo,
            },
            idToken: tokens.idToken,
            isAuthenticated: true,
            isLoading: false,
          });
        } catch (error) {
          console.error('Sign in failed:', error);
          set({ isLoading: false });
          throw error;
        }
      },

      signOut: async () => {
        try {
          await GoogleSignin.signOut();
          await SecureStore.deleteItemAsync('google_id_token');
          set({
            user: null,
            idToken: null,
            isAuthenticated: false,
          });
        } catch (error) {
          console.error('Sign out failed:', error);
        }
      },

      restoreSession: async () => {
        set({ isLoading: true });
        try {
          const isSignedIn = await GoogleSignin.isSignedIn();
          if (isSignedIn) {
            const userInfo = await GoogleSignin.getCurrentUser();
            const tokens = await GoogleSignin.getTokens();
            
            if (userInfo && tokens.idToken) {
              await SecureStore.setItemAsync('google_id_token', tokens.idToken);
              set({
                user: {
                  id: userInfo.user.id,
                  email: userInfo.user.email,
                  name: userInfo.user.name || '',
                  photo: userInfo.user.photo,
                },
                idToken: tokens.idToken,
                isAuthenticated: true,
              });
            }
          }
        } catch (error) {
          console.error('Session restore failed:', error);
        } finally {
          set({ isLoading: false });
        }
      },
    }),
    {
      name: 'auth-storage',
      storage: createJSONStorage(() => secureStorage),
      partialize: (state) => ({ user: state.user }), // Only persist user, not token
    }
  )
);
```

## Generator Store (Transient, Not Persisted)

```typescript
// src/stores/generatorStore.ts
import { create } from 'zustand';

interface GeneratorState {
  keywords: string[];
  selectedKeywords: string[];
  panelCount: number;
  isGenerating: boolean;
  progress: number;
  progressMessage: string;

  setKeywords: (keywords: string[]) => void;
  toggleKeyword: (keyword: string) => void;
  setPanelCount: (count: number) => void;
  setGenerating: (isGenerating: boolean) => void;
  setProgress: (progress: number, message: string) => void;
  reset: () => void;
}

export const useGeneratorStore = create<GeneratorState>((set, get) => ({
  keywords: [],
  selectedKeywords: [],
  panelCount: 4,
  isGenerating: false,
  progress: 0,
  progressMessage: '',

  setKeywords: (keywords) => set({ keywords }),
  
  toggleKeyword: (keyword) => {
    const { selectedKeywords } = get();
    const isSelected = selectedKeywords.includes(keyword);
    
    if (isSelected) {
      set({ selectedKeywords: selectedKeywords.filter(k => k !== keyword) });
    } else if (selectedKeywords.length < 5) {
      set({ selectedKeywords: [...selectedKeywords, keyword] });
    }
  },

  setPanelCount: (panelCount) => set({ panelCount }),
  
  setGenerating: (isGenerating) => set({ isGenerating }),
  
  setProgress: (progress, progressMessage) => set({ progress, progressMessage }),
  
  reset: () => set({
    selectedKeywords: [],
    panelCount: 4,
    isGenerating: false,
    progress: 0,
    progressMessage: '',
  }),
}));
```

## Usage Pattern

```typescript
// In components
import { useCreditsStore } from '@/stores/creditsStore';
import { useAuthStore } from '@/stores/authStore';

function MyComponent() {
  const { total, hasCredits, fetchStatus } = useCreditsStore();
  const { user, signIn, signOut } = useAuthStore();

  useEffect(() => {
    if (user) {
      fetchStatus();
    }
  }, [user]);

  // ...
}
```

## Hydration on App Launch

```typescript
// app/_layout.tsx
import { useAuthStore } from '@/stores/authStore';
import { useCreditsStore } from '@/stores/creditsStore';

export default function RootLayout() {
  const restoreSession = useAuthStore(s => s.restoreSession);
  const fetchCredits = useCreditsStore(s => s.fetchStatus);
  const isAuthenticated = useAuthStore(s => s.isAuthenticated);

  useEffect(() => {
    async function init() {
      await initializeAppCheck();
      await restoreSession();
    }
    init();
  }, []);

  useEffect(() => {
    if (isAuthenticated) {
      fetchCredits();
    }
  }, [isAuthenticated]);

  // ...
}
```