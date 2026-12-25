---
title: Reading personality from a face, now in your browser
description: Please still don't take it seriously 😉
date: '2026-11-11'
tags:
- personality
- big-five
- web-apps
- machine-learning
- embeddings
- generative-ai
- fun-with-data
- agentic-ai
- validity
- computer-vision
- ai-ethics
original: https://blog-about-people-analytics.netlify.app/posts/2026-11-10-detecting-personality-in-the-face-app/
---

Back in May 2025, I wrote about [a small experiment](https://blog-about-people-analytics.netlify.app/posts/2025-05-20-detecting-personality-in-the-face/): a Python script that compares your facial photo with composite faces of people scoring high and low on the Big Five traits (borrowed from [Little & Perrett, 2007](https://bpspsychub.onlinelibrary.wiley.com/doi/10.1348/000712606X109648)) and then guesses which side of each trait you fall on.

The catch was that trying it meant cloning a repo and installing deepface, which isn't everyone's idea of a fun evening.

I wanted to give Fable 5.2, the new model from Anthropic, a try, and this looked like a nice test case: take my old script and turn it into an app anyone can open. It took two prompts in Claude Code. The first got me [a working app](https://lstehlik2809.github.io/estimating-personality-from-a-facial-photo-app/) hosted on GitHub Pages, and the second added cropping and a nicer design.

When you open the app, it’s my face you get to play with. Take extraversion, for example. The rather blurry face on the left is what you get when you average the faces of 15 men who scored low on extraversion. Do the same for 15 men who scored high and you get the face on the right. Apparently, I look more like the former.

<a href="https://lstehlik2809.github.io/estimating-personality-from-a-facial-photo-app/" target="_blank" rel="noopener">![My photo alongside five pairs of male composite faces. For extraversion, FaceNet puts me closer to the men who scored low.](./detecting-personality-in-the-face-app/faces-and-the-big-five-example.png)</a>

To try it on yourself, upload a photo or take one with your webcam and pick the male or female set of composites. The app finds your face and crops the photo for you. You can also do the cropping yourself.

FaceNet-512, the same model I used in the Python script via deepface, turns the photos into embeddings. For each of the five traits, you can then see which of the two composite faces yours is more similar to and by how much (in terms of cosine similarity).

The first time you try it with your own photo, your browser downloads the model (about 45 MB) and the software to run it. Your photo never leaves your device.

I tried the app and the original script on the same photo and got the same verdict on all five traits. The actual numbers differed slightly, as the two use different face detectors.

For some of the pairs, the two cosine similarities were so close that I wondered if just cropping my photo a bit differently would be enough to reverse the verdict.

You can try this yourself. “Tighter” automatically trims 5% off each edge of the crop you started with. Select “Both” and you’ll see what difference, if any, it makes.

In my case (using the male composites), all five verdicts stayed the same. For conscientiousness, though, the difference in cosine similarity went from +0.067 to +0.100. As far as I know, my conscientiousness remained pretty much the same throughout the exercise. 😉

⚠️ A few caveats before you try it out.

* I'm definitely not claiming this is a valid and reliable way to measure anyone's personality. There may be some signal in faces, but it's so weak and noisy that it's not very practical.
* The composites average just 15 faces each, all from students around 20 years old who, judging by the images, look white (the paper doesn't report ethnicity). The further your face is from that group, the less the comparison means, and it didn't mean much to begin with.
* It worked relatively well for me and a few friends with the original script, but I still haven't tested it more widely.
* Try it on your own face, for fun. Please don't use it on candidates, colleagues or anyone else who didn't ask for it.

If you give it a shot, let me know how far off it was 😉

👉 [Link to the app](https://lstehlik2809.github.io/estimating-personality-from-a-facial-photo-app/) and [to the code](https://github.com/lstehlik2809/estimating-personality-from-a-facial-photo-app).

<!-- RELATED:BEGIN -->
## Related notes
- [[detecting-personality-in-the-face|Can a simple algorithm read your personality from your face?]]
- [[face-reader|What does my face do in meetings?]]
- [[openai-personality-interpretation|Ask your personality using GPT]]
- [[personality-and-body-language|Personality in motion: body language and the Big Five]]
- [[ona-and-face-similarity|When facial similarity meets Network Science]]
<!-- RELATED:END -->

---
> 📄 Read the [original post with full outputs](https://blog-about-people-analytics.netlify.app/posts/2026-11-10-detecting-personality-in-the-face-app/) on my blog.
