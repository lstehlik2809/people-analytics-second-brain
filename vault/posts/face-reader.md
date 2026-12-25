---
title: What does my face do in meetings?
description: A week of tracking my facial expressions with a webcam.
date: '2026-11-11'
tags:
- web-apps
- meetings
- fun-with-data
- validity
- computer-vision
- ai-ethics
original: https://blog-about-people-analytics.netlify.app/posts/2026-11-11-face-reader/
---

Recently, I ran a small, fun “experiment” with my own facial expressions during a week of meetings.

As a private side project, I built a little app for that. It shows live scores for eight basic facial expressions. You can fine-tune it for your own face and camera placement by teaching it what you look like when you’re relaxed and giving it examples of other expressions. You can also record the scores and export them with timestamps as a CSV. It all runs in your browser, so your video stays on your device. It only uses your own webcam, so it never sees the other people on your screen.

What did I find? Well, not much, which can actually be a good thing, as it means my face is apparently less of a giveaway than I feared 🤭

Still, I found a few things interesting. My “happy” faces tended to show up most often at the beginning and end of meetings 🙂 A lower camera made me look angry to the app even when I wasn’t 👺 And I can’t make a clean contempt face, however hard I try. Probably for the best 🙃

If you want to run your own small “experiment”, you can try [Face Reader](https://lstehlik2809.github.io/face-emotion-reader/) for free.

You can now try it with your webcam off, too. Click **Demo without camera** to play 20 seconds of simulated scores. See that gap halfway through the timeline? Drag the slider to the 11-second mark. That’s what it looks like when the app loses sight of your face.

Click **View results** to see how often each expression came out on top while the face was in view. You can also download the demo data as a CSV.

<figure style="text-align:center;">

  <a href="https://lstehlik2809.github.io/face-emotion-reader/" target="_blank" rel="noopener">![Face Reader demo with the camera off. Happy scores 84% at two seconds. A gap from 10 to 12 seconds marks when no face was detected.](./face-reader/face-reader-demo.png)</a>

</figure>

⚠️ Just keep in mind that the scores are guesses about what your face looks like on camera. The same expression can go with very different feelings. Lighting and camera angle can change the scores. The model can mislabel subtle expressions, and smoothing can hide brief ones. Your browser can also slow or pause the recording if you leave it running in the background.

<span style="color: #8B0000;"><strong>One more thing: this is a toy for self-curiosity only. Please don’t point it at colleagues, employees, or candidates. In the EU, that kind of use is prohibited, and rightly so.</strong></span>

Have fun!

<!-- RELATED:BEGIN -->
## Related notes
- [[detecting-personality-in-the-face-app|Reading personality from a face, now in your browser]]
- [[detecting-personality-in-the-face|Can a simple algorithm read your personality from your face?]]
- [[personality-and-body-language|Personality in motion: body language and the Big Five]]
- [[ona-and-face-similarity|When facial similarity meets Network Science]]
- [[people-analytics-that-comes-to-you|People Analytics that comes to you]]
<!-- RELATED:END -->

---
> 📄 Read the [original post with full outputs](https://blog-about-people-analytics.netlify.app/posts/2026-11-11-face-reader/) on my blog.
