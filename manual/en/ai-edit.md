# Cut a 30-second interview with AI

Build an opener from three interviews. Begin with a guest freezing under the lights, cut to someone who nearly walked out, then end on applause. The quotes and times below are illustrative. Substitute your own subject and source names.

## Prepare a practice project

1. [Configure a model with tool calling](./assistant.md). Import three interviews cleared for this exercise. Check the filenames in **Project**. This guide calls them A, B and C.
2. Press **Ctrl+Shift+N** to create an empty sequence called Interview 30. Check the frame rate and save a copy. Confirm the empty sequence in **Program Viewer**.
3. [Transcribe the sources locally](./speech.md). Check names, speakers and negatives first. Leave caption creation until the picture is cut.

## Step 1 · Find the words {#quotes}

In **AI Assistant → Context**, allow transcript and silence searches. Leave **Autonomous edit** off. Try this prompt.

> Find one answer from each of A, B and C about their first live show. Give the filename, exact words and source in and out points. Include one sentence of context on either side. Flag missing answers. Leave the timeline unchanged.

| Source | Example source time | Excerpt | Review question |
| --- | --- | --- | --- |
| A | 00:02:14 | I nearly left before the show. | Was the speaker discussing a different performance? |
| B | 00:08:31 | The lights came up. I froze. | Should the reaction before the line stay? |
| C | 00:04:06 | Then I heard my dad clap. | Is applause audible in the recording? |

Open each original in **Source Viewer**. Locate the source time, mark the candidate with **I** and **O**, then press **Shift+Space** to listen. Source times refer to the recording. They will change when you place the excerpt in a sequence. Try synonyms or supply your own ranges if recognition missed a keyword.

## Step 2 · Choose a cut by expression {#frames}

A vision-capable model can inspect up to ten frames at a time. After confirming that the pictures may be shared, request a narrow comparison.

> Compare three frames of B, half a second before “the lights,” at the first word and half a second later. Which shows the change in expression most clearly? Explain and give source times. Hold off on editing.

Use the comparison as a starting point. Step through the source to check blinks, breathing and lip movement. Move the in point earlier if the expression leads the voice. If you cannot share frames, do this review yourself.

## Step 3 · Build a rough cut {#rough-cut}

Check that Interview 30 is still active. **Autonomous edit** allows inspection of all imported media and any frame, and changes to the current sequence. To keep those permissions off, [insert the approved ranges manually](./edit.md).

> Put the approved answers in the empty sequence in order B, A, C with synchronized original sound. Aim for 8, 12 and 10 seconds respectively. Keep complete thoughts and shorten long gaps between sentences. Report missing duration without retiming or generating footage.

Expand **Tools** to review the operations. The assistant can place, split and trim clips. Results depend on the model, permissions and footage. Listen to each edit, then play the sequence. With the target durations, the second shot starts at 8 seconds and the third at 20.

## Step 4 · Give the applause an extra second

> If C has a second of natural silence before the in point, keep it. Trim one second from the tail of A to preserve the total and the other cuts. Stop if this would cut off a word or if there is insufficient footage.

| Shot | First pass | Revised |
| --- | --- | --- |
| B | 0–8 s | 0–8 s |
| A | 8–20 s | 8–19 s |
| C | 20–30 s | 19–30 s |

This [rolls the second edit](./trim.md) one second earlier. If there are no spare frames, keep the original edit. Listen with your eyes closed for clipped words, then review the action. Stop an unwanted operation, return to the timeline and use **Ctrl+Z** one step at a time.

## Step 5 · Caption and deliver

1. After picture lock, ask for captions in the current order or [transcribe the final mix and create a caption track](./speech.md). Choose one approach to avoid duplicate cues.
2. If you need a lower third, specify the name, position, start and duration. Check that [titles and keyframes](./titles.md) leave faces visible. Listen to the straight cut before asking for a transition.
3. Check the opening, both cuts and the final line. At 30 fps the target duration is 900 frames. Press **Ctrl+M** to [export](./export.md). Verify sync and captions in a separate player.

For additional cutaways, see [Generate and import media](./ai-media.md).
