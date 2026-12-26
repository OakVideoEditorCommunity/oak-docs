# Set up Oak AI and control access

Oak 0.6 can transcribe media locally with Whisper and use an AI assistant to operate editing tools. To try the complete workflow, configure chat below and follow [Cut a 30-second interview with AI](./ai-edit.md).

## Choose the tools you need

| Goal | Requirements | Start here |
| --- | --- | --- |
| Transcribe dialogue and create captions | Local Whisper model, no chat account required | [Local transcription](./speech.md) |
| Search quotes and pauses | OpenAI-compatible chat service, model with tool calling and transcript search permission | [Shortlist answers](./ai-edit.md#quotes) |
| Compare expressions and framing | Vision-capable model and access to the relevant frames | [Choose cut points](./ai-edit.md#frames) |
| Edit the timeline directly | Tool-capable model with autonomous editing enabled | [Build a rough cut](./ai-edit.md#rough-cut) |
| Create supporting shots | Separate image or video generation service | [Generate and import media](./ai-media.md) |

## Connect a chat service

1. Open **Window → AI Assistant** and click **AI settings**. On first launch you can also choose **Set up AI, generation models and speech**.
2. Enter the provider’s compatible base URL or full chat completions endpoint in **Service URL**. Use HTTPS for remote services. Loopback HTTP works locally. Check that you have the API endpoint rather than a web sign-in page.
3. Enter an **API key** if required. Keys are bound to the service URL. Re-enter the key after changing addresses. Keep it out of the conversation.
4. Click **Scan models** and choose from **Scanned models**. For services without a model list, enter the exact identifier under **Manual model**. A successful scan only confirms access to the list.
5. Click **Save and continue**. Select **Skip generation models** if you do not need generated media. Set up Whisper in step three if needed. Check the active model in the assistant panel.

With media sharing and autonomous editing off, ask “Explain a roll edit in one sentence.” After a text response, test tool use in a practice project. For offline transcription alone, choose **Skip AI** in step one and skip generation in step two.

## Choose what to share in Context

Expand **Context** before sending a message. Read the summary and start with a project copy containing only authorized media.

- **Transcript and silence searches** cover text and timing across all media and sequences. Keep frames off when searching for quotes. Names, interview text and timings can themselves be sensitive.
- **Any-frame access** allows requests for source or sequence frames. Review the scope of a one-off comparison before allowing ongoing access.
- **Node and plug-in lists** expose available built-in nodes and OpenFX plug-ins. Check what is installed before requesting an effect.
- **Autonomous edit** grants access to project information, imported media, nodes and any frame, and allows changes to the current sequence. Transcript and silence searches have a separate permission. Leave autonomous editing off for a shortlist.

::: warning Cloud services and confirmations
Even a locally produced transcript may reach a cloud service when you authorize a search. Check the endpoint, media permissions and team requirements first. Leave **YOLO (skip confirmations)** off to review access requests and potentially billable third-party calls.
:::

## Review and undo changes

Expand **Tools** in the conversation. Check the target media, operation order and completion status. If the wrong material is affected, stop the task first and inspect the timeline. Stopping leaves completed edits in place. Focus the timeline and press **Ctrl+Z** to undo one operation at a time. Before continuing a saved conversation, verify the active project, sequence and selection.

## Troubleshooting

| Symptom | What to check |
| --- | --- |
| Model scan fails | Verify URL, network and key. Check model listing support or enter the identifier manually. |
| Chat works but quotes are missing | Check tool calling, transcript access in Context, audio and recognition language. |
| Dialogue is found but expressions are missing | Check vision support, frame permission and whether the request targets source or sequence frames. |
| The assistant only describes edits | Check the target sequence, track locks, tool history and autonomous editing permission. |
