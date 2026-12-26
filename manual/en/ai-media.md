# Generate and import cutaways

Two answers sound natural together, but the speaker jumps across the frame. Cover the cut with two seconds of an empty stage while keeping the interview audio. Look for real footage first. If you generate an illustration, label it in the finished piece so viewers can distinguish it from an event recording.

## Connect a generator

1. Open **Window → AI Assistant → AI settings**. After [setting up chat](./assistant.md), configure **Image** or **Video** in step two. For a still, you only need the image profile.
2. For local ComfyUI, run the workflow in ComfyUI first. Verify that the models are installed and the output saves correctly. Supply the server address and workflow for your adapter. With a custom JSON template, check the prompt, dimensions and output node against the working graph.
3. For a cloud service, verify the endpoint, key and generation model. Check the supported sizes, durations and reference image options. Chat access alone does not guarantee access to generation.
4. Select **Choose generated media folder** in the assistant. Choose a writable folder you plan to keep. Images and videos share this destination within the project. Include these files in project handoffs.

## Try one still

Keep individual confirmations enabled and YOLO off. Adapt the dimensions to your provider.

> Generate one landscape 16:9 image for the interview. An empty stage seen from the audience, a warm spotlight on a single standing microphone. No people, text or logos. Leave the timeline unchanged.

Review the prompt and dimensions in **Generate image**. If **Also send this reference frame** appears, check the preview. Leave it unchecked for text-only generation. A reference goes to the generation service, so verify the destination even when chat runs locally.

Choose **Generate and import**. When the job finishes, find the asset in **Project** and inspect framing and details in **Source Viewer**. If the still tells the story, use it directly.

## Add motion if needed

> Generate two seconds of landscape video. Keep the empty stage and camera still. Fade the spotlight up while the microphone stays fixed. No captions or music.

Check the duration, dimensions and provider pricing before submitting in **Generate video**. If the model offers only a longer fixed duration, select two stable seconds. Step through the frames to check for jitter, distortion and flicker. Stopping locally may leave a billable remote job running. Check its status before retrying.

## Cover the edit

The first cut in the [interview exercise](./ai-edit.md#rough-cut) falls at eight seconds. Place the new asset on V2 from seven to nine seconds, keeping V1 and the interview audio intact. Use only the picture if the video includes sound. Follow the [cutaway exercise](./first-story.md#cutaway) and play from six to ten seconds. Listen for continuous speech and check that titles and captions remain visible.

## Find a missing result

- **No confirmation dialog** — Ask explicitly for generation and check the corresponding image or video profile.
- **Request rejected** — Check the generator’s own credentials and quota. For a parameter error, try the model’s default dimensions without a reference.
- **Job complete but no asset in Project** — Check the destination folder. If a playable file exists, import it manually. If the folder is empty, check free space, write access and the workflow output node before generating again.
