# Generation with Polling

No SSE in React Native. Use polling with 2-second intervals.

## Backend: Async Generation

```python
# routes/generation.py
import uuid
from threading import Thread

# In-memory task store (use Redis in production)
generation_tasks = {}

@app.route("/generate-start", methods=["POST"])
@require_auth
@require_app_check
def start_generation():
    """Start async generation, return task ID for polling."""
    user_id = get_user_id_from_token()
    data = request.json
    
    task_id = str(uuid.uuid4())

    # Deduct credit
    if not deduct_credit(user_id):
        return jsonify({"error": "Insufficient credits"}), 402

    # Initialize task
    generation_tasks[task_id] = {
        "status": "pending",
        "progress": 0,
        "message": "Starting generation...",
        "result": None,
    }

    # Start async generation
    def run_generation():
        try:
            generation_tasks[task_id]["progress"] = 10
            generation_tasks[task_id]["message"] = "Analyzing keywords..."
            
            # Grok Vision analysis
            controlled_response = analyze_keywords(data['keywords'], data['panel_count'])
            
            generation_tasks[task_id]["progress"] = 40
            generation_tasks[task_id]["message"] = "Generating controlled image..."
            
            controlled_image = generate_controlled_image(controlled_response)
            
            generation_tasks[task_id]["progress"] = 70
            generation_tasks[task_id]["message"] = "Creating story panels..."
            
            story_result = generate_story(controlled_image, data['panel_count'])
            
            generation_tasks[task_id]["progress"] = 100
            generation_tasks[task_id]["status"] = "completed"
            generation_tasks[task_id]["result"] = {
                "controlled_image": controlled_image,
                "story_image": story_result["image"],
                "story_text": story_result["text"],
            }
            
        except Exception as e:
            generation_tasks[task_id]["status"] = "failed"
            generation_tasks[task_id]["error"] = str(e)
            # Refund credit on failure
            add_credits_to_user(user_id, 1)

    Thread(target=run_generation).start()

    return jsonify({"taskId": task_id})


@app.route("/task-status/<task_id>", methods=["GET"])
@require_auth
@require_app_check
def get_task_status(task_id):
    """Poll for generation status."""
    task = generation_tasks.get(task_id)
    if not task:
        return jsonify({"error": "Task not found"}), 404

    response = {
        "status": task["status"],
        "progress": task["progress"],
        "message": task["message"],
    }
    
    if task["status"] == "completed":
        response["result"] = task["result"]
        # Cleanup task after retrieval
        del generation_tasks[task_id]
    elif task["status"] == "failed":
        response["error"] = task.get("error", "Unknown error")
        del generation_tasks[task_id]

    return jsonify(response)
```

## Mobile: Polling Service

```typescript
// src/services/generationService.ts
import api from './api';

interface GenerationRequest {
  keywords: string[];
  panelCount: number;
}

interface GenerationProgress {
  status: 'pending' | 'processing' | 'completed' | 'failed';
  progress: number;
  message: string;
  result?: GenerationResult;
  error?: string;
}

interface GenerationResult {
  controlled_image: string;  // base64
  story_image: string;       // base64
  story_text: string;
}

export async function generateWithPolling(
  request: GenerationRequest,
  onProgress: (progress: GenerationProgress) => void
): Promise<GenerationResult> {
  // 1. Start generation
  const { data: { taskId } } = await api.post('/generate-start', {
    keywords: request.keywords,
    panel_count: request.panelCount,
  });

  // 2. Poll for status
  return new Promise((resolve, reject) => {
    const poll = async () => {
      try {
        const { data } = await api.get<GenerationProgress>(`/task-status/${taskId}`);
        onProgress(data);

        if (data.status === 'completed' && data.result) {
          resolve(data.result);
        } else if (data.status === 'failed') {
          reject(new Error(data.error || 'Generation failed'));
        } else {
          // Continue polling every 2 seconds
          setTimeout(poll, 2000);
        }
      } catch (error) {
        reject(error);
      }
    };

    poll();
  });
}
```

## Usage in Component

```typescript
// app/(main)/generator.tsx
import { generateWithPolling } from '@/services/generationService';
import { saveGeneration } from '@/utils/imageStorage';

const [progress, setProgress] = useState(0);
const [message, setMessage] = useState('');
const [isGenerating, setIsGenerating] = useState(false);

async function handleGenerate() {
  setIsGenerating(true);
  
  try {
    const result = await generateWithPolling(
      { keywords: selectedKeywords, panelCount },
      (update) => {
        setProgress(update.progress);
        setMessage(update.message);
      }
    );

    // Save to file storage (not base64 in memory)
    const saved = await saveGeneration(
      result.controlled_image,
      result.story_image,
      { keywords: selectedKeywords, panelCount, storyText: result.story_text }
    );

    // Navigate to result
    router.push(`/result/${saved.id}`);
    
  } catch (error) {
    Alert.alert('Error', error.message);
  } finally {
    setIsGenerating(false);
  }
}
```

## Progress UI Component

```typescript
// src/components/generator/GenerationProgress.tsx
interface Props {
  progress: number;
  message: string;
}

export function GenerationProgress({ progress, message }: Props) {
  return (
    <View style={styles.container}>
      <View style={styles.progressBar}>
        <View style={[styles.progressFill, { width: `${progress}%` }]} />
      </View>
      <Text style={styles.message}>{message}</Text>
      <Text style={styles.percent}>{progress}%</Text>
    </View>
  );
}
```