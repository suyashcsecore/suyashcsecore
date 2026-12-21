<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/sm-starfall-still.svg">
  <img width="100%" src="assets/sm-starfall.svg" alt="SM moon, shooting stars and a waterfront train · Suyash Mishra · KIIT CSE 2028 · Bhubaneswar · Full-stack web and AI/ML · Open to internships and collaborations">
</picture>

<p align="center">
<a href="https://linkedin.com/in/suyashmishra2006"><img src="https://img.shields.io/badge/LinkedIn-Suyash_Mishra-454277?style=for-the-badge&labelColor=161B34" alt="LinkedIn"></a>
<a href="mailto:suyashcsecore@gmail.com"><img alt="Email Suyash" src="https://img.shields.io/badge/Email-Contact-454277?style=for-the-badge&labelColor=161B34&logo=gmail&logoColor=white"></a>
<img alt="GitHub followers" src="https://img.shields.io/github/followers/suyashcsecore?style=for-the-badge&labelColor=161B34&color=454277&logo=github">
<img src="https://komarev.com/ghpvc/?username=suyashcsecore&style=for-the-badge&color=454277&label=visitors" alt="Profile visits">
</p>

<p align="center">
  <a href="#-ls-projects--featured-work">Projects</a>　·　<a href="#-cat-stacktxt--tech-stack">Stack</a>　·　<a href="#-git-log---oneline--professional-experience">Experience</a>　·　<a href="#-git-stats--github-analytics">Analytics</a>　·　<a href="#-contact---all">Contact</a>
</p>

## `$ whoami` · Professional summary

I’m **Suyash Mishra**, a B.Tech Computer Science and Engineering student at **KIIT, Bhubaneswar (Class of 2028)**. Specializing in Full-stack Web Development (MERN, TypeScript), AI/ML, and Cloud Technologies.
Experienced in building scalable REST APIs, JWT-based authentication systems, and responsive user interfaces. Strong foundation
in Data Structures & Algorithms (250+ LeetCode problems), Machine Learning, NLP, and Deep Learning, with hands-on experience
through production internships, a Top-50 hackathon finish, and technical communities. [Get in touch ↗](mailto:suyashcsecore@gmail.com)

## `$ jshell` · Can you book the car?

A Wheelio rental covers June 10 through June 12, **including the return day**. Which of these three requests can we accept for the same car? Try this in JShell.

```java
boolean available(int start, int end) {
    return end < 10 || start > 12;
}

available(8, 10)
available(9, 14)
available(13, 15)
```

<details>
<summary><b>See the results and the edge case</b></summary>

Only **June 13–15** is available. JShell returns `false`, `false`, then `true`.

June 8–10 shares one day with the rental. June 9–14 surrounds the entire rental, so checking whether either requested date falls inside June 10–12 would miss the conflict.

For valid date ranges, a request is free only if it **ends before** the rental starts or **starts after** it ends. [See Wheelio’s booking controller ↗](https://github.com/suyashcsecore/wheelio_1/blob/main/server/controllers/bookingController.js)

</details>

## `$ ls projects/` · Featured work

<picture>
  <source media="(prefers-reduced-motion: reduce) and (prefers-color-scheme: dark)" srcset="assets/fuji-dusk-still.svg">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/fuji-dawn-still.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/fuji-dusk.svg">
  <img src="assets/fuji-dawn.svg" width="100%" alt="A bullet train crosses a lake below Mount Fuji as cherry petals drift past a torii gate and pagoda">
</picture>

### [Konnichiwa Japan](https://github.com/suyashcsecore/Konnichiwa_Japan) · [Live demo ↗](https://konnichiwa-japan-full.vercel.app/)

**34th out of 575+ teams** · Smart India Hackathon 2026, KIIT internal selection · Team TechTitans

We built a relocation platform for KIIT students preparing to study or work in Japan. I connected the React interface to a modular Node.js and Express backend with MongoDB. Clerk handles sign-in and session management.

| Feature | What I built |
| --- | --- |
| Smart Garbage Assistant | A Qwen vision model on Groq classifies waste from a photo and suggests how to sort it. |
| Medical reports | The app extracts text from multi-page PDFs, then uses Gemini to summarize the report in English and translate the summary into Japanese. |
| Hospital Finder | Nominatim locates a place in Japan. The Overpass API finds nearby hospitals using OpenStreetMap data. Users can open a result in Google Maps. |
| Cultural learning | Interactive games built with React, Tailwind CSS and Framer Motion help students practice everyday customs. |

**Hackathon results** · Our waste classifier returned results in under **1.2 seconds per query** in the hackathon build. We used Antigravity to prototype API integrations and estimated a **40% reduction** in MVP development time during the sprint.

`React` · `Node.js` · `Express` · `MongoDB` · `Clerk` · `Gemini` · `Groq`

<details>
<summary><b>Under the hood · How the bilingual summary works</b></summary>

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/translation-still.svg?v=verified2">
  <img width="100%" src="assets/translation.svg?v=verified2" alt="pdf-parse extracts PDF text. Gemini produces an English summary and translates that summary into Japanese.">
</picture>

The [PDF controller](https://github.com/suyashcsecore/Konnichiwa_Japan/blob/main/server/controllers/medicalHistoryController.js) uses `pdf-parse` to extract text. If a scan has no readable text, processing stops. The [Gemini service](https://github.com/suyashcsecore/Konnichiwa_Japan/blob/main/server/services/healthAIService.js) generates a concise English summary and translates it into Japanese.

[Explore the source](https://github.com/suyashcsecore/Konnichiwa_Japan) · [Try the app](https://konnichiwa-japan-full.vercel.app/)

</details>

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/wheelio-riviera-still.svg">
  <img width="100%" src="assets/wheelio-riviera.svg" alt="A deep green coupe with bronze wheels passes a terraced seaside village and sailboats at golden hour">
</picture>

### [Wheelio](https://github.com/suyashcsecore/wheelio_1) · [Live demo ↗](https://wheelio-frontend.vercel.app/)

I built a **full-stack car rental platform** with separate customer and fleet-owner portals. Customers search available vehicles and manage bookings. Owners manage listings, review requests, and track revenue from confirmed bookings.

- **Booking API** — Express middleware protects routes with JWT authentication. The server checks pickup and return dates against existing bookings for the same car.
- **Data and media** — Mongoose models connect users, vehicles, and bookings. Multer handles uploads, and ImageKit serves optimized WebP photos. The project’s reported reduction in image payload size was **60%**.
- **Frontend** — React Context and custom hooks manage shared state. Tailwind CSS and Motion power the responsive interface and transitions.

`React` · `Node.js` · `Express` · `MongoDB` · `Tailwind CSS` · `JWT` · `ImageKit`

<details>
<summary><b>Under the hood · What counts as a double booking?</b></summary>

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/booking-still.svg?v=verified2">
  <img width="100%" src="assets/booking.svg?v=verified2" alt="A June 10–12 booking overlaps a June 11–13 request. June 13–15 is clear of the original booking.">
</picture>

For a car booked **June 10–12**, a request for **June 11–13** overlaps. A request starting **June 12** also overlaps because the [availability check](https://github.com/suyashcsecore/wheelio_1/blob/main/server/controllers/bookingController.js) includes both endpoints. June 13 is the first day clear of that booking.

I used Multer for uploads. The [image transformations](https://github.com/suyashcsecore/wheelio_1/blob/main/server/controllers/ownerController.js) resize car photos to 1,280 pixels wide and serve WebP with automatic quality settings.

[Explore the source](https://github.com/suyashcsecore/wheelio_1) · [Try the app](https://wheelio-frontend.vercel.app/)

</details>

## `$ cat stack.txt` · Tech stack

<table>
<tr><td width="148"><b>Languages</b></td><td>
<img alt="Java" title="Java" width="38" height="38" src="https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/java/java-original.svg">　<img alt="Python" title="Python" width="38" height="38" src="https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/python/python-original.svg">　<img alt="JavaScript" title="JavaScript" width="38" height="38" src="https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/javascript/javascript-original.svg">　<img alt="TypeScript" title="TypeScript" width="38" height="38" src="https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/typescript/typescript-original.svg">　<img alt="C" title="C" width="38" height="38" src="https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/c/c-original.svg">　<img alt="C++" title="C++" width="38" height="38" src="https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/cplusplus/cplusplus-original.svg">　<img alt="Bash" title="Bash" width="38" height="38" src="https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/bash/bash-original.svg">　<img alt="Markdown" title="Markdown" width="38" height="38" src="https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/markdown/markdown-original.svg">
<br><sub>Java · Python · JavaScript · TypeScript · C · C++ · Bash · Markdown</sub></td></tr>
<tr><td width="148"><b>Frontend</b></td><td>
<img alt="React" title="React" width="38" height="38" src="https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/react/react-original.svg">　<img alt="Redux" title="Redux" width="38" height="38" src="https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/redux/redux-original.svg">　<img alt="Vite" title="Vite" width="38" height="38" src="https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/vitejs/vitejs-original.svg">　<img alt="Tailwind" title="Tailwind" width="38" height="38" src="https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/tailwindcss/tailwindcss-original.svg">　<img alt="HTML" title="HTML" width="38" height="38" src="https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/html5/html5-original.svg">　<img alt="CSS" title="CSS" width="38" height="38" src="https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/css3/css3-original.svg">　<img alt="Axios" title="Axios" width="38" height="38" src="https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/axios/axios-plain.svg">　<img alt="React Router" title="React Router" width="38" height="38" src="https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/reactrouter/reactrouter-original.svg">　<img alt="React Hook Form" title="React Hook Form" width="38" height="38" src="https://cdn.simpleicons.org/reacthookform">　<img alt="Motion" title="Motion" width="38" height="38" src="https://cdn.simpleicons.org/framer">
<br><sub>React · Redux · Vite · Tailwind · HTML · CSS · Axios · React Router · React Hook Form · Motion</sub></td></tr>
<tr><td width="148"><b>Backend</b></td><td>
<img alt="Node.js" title="Node.js" width="38" height="38" src="https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/nodejs/nodejs-original.svg">　<img alt="Express" title="Express" width="38" height="38" src="https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/express/express-original.svg">　<img alt="npm" title="npm" width="38" height="38" src="https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/npm/npm-original-wordmark.svg">　<img alt="JWT" title="JWT" width="38" height="38" src="https://cdn.simpleicons.org/jsonwebtokens">　<img alt="Nodemon" title="Nodemon" width="38" height="38" src="https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/nodemon/nodemon-original.svg">　<img alt="Clerk" title="Clerk" width="38" height="38" src="https://cdn.simpleicons.org/clerk">　<img alt="ImageKit" title="ImageKit" width="38" height="38" src="https://www.google.com/s2/favicons?domain=imagekit.io&sz=64">
<br><sub>Node.js · Express · npm · JWT · Nodemon · Clerk · ImageKit</sub></td></tr>
<tr><td width="148"><b>Databases</b></td><td>
<img alt="MongoDB" title="MongoDB" width="38" height="38" src="https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/mongodb/mongodb-original.svg">　<img alt="MySQL" title="MySQL" width="38" height="38" src="https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/mysql/mysql-original.svg">　<img alt="SQLite" title="SQLite" width="38" height="38" src="https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/sqlite/sqlite-original.svg">　<img alt="Supabase" title="Supabase" width="38" height="38" src="https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/supabase/supabase-original.svg">　<img alt="Firebase" title="Firebase" width="38" height="38" src="https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/firebase/firebase-original.svg">　<img alt="Mongoose" title="Mongoose" width="38" height="38" src="https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/mongoose/mongoose-original.svg">
<br><sub>MongoDB · MySQL · SQLite · Supabase · Firebase · Mongoose</sub></td></tr>
<tr><td width="148"><b>Cloud &amp; hosting</b></td><td>
<img alt="AWS" title="AWS" width="38" height="38" src="https://skillicons.dev/icons?i=aws">　<img alt="Vercel" title="Vercel" width="38" height="38" src="https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/vercel/vercel-original.svg">　<img alt="Netlify" title="Netlify" width="38" height="38" src="https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/netlify/netlify-original.svg">　<img alt="Linux" title="Linux" width="38" height="38" src="https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/linux/linux-original.svg">　<img alt="Render" title="Render" width="38" height="38" src="https://cdn.simpleicons.org/render">
<br><sub>AWS · Vercel · Netlify · Linux · Render</sub></td></tr>
<tr><td width="148"><b>AI &amp; data</b></td><td>
<img alt="NumPy" title="NumPy" width="38" height="38" src="https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/numpy/numpy-original.svg">　<img alt="pandas" title="pandas" width="38" height="38" src="https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/pandas/pandas-original.svg">　<img alt="Matplotlib" title="Matplotlib" width="38" height="38" src="https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/matplotlib/matplotlib-original.svg">　<img alt="Seaborn" title="Seaborn" width="38" height="38" src="https://seaborn.pydata.org/_static/logo-mark-lightbg.svg">　<img alt="scikit-learn" title="scikit-learn" width="38" height="38" src="https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/scikitlearn/scikitlearn-original.svg">　<img alt="Jupyter" title="Jupyter" width="38" height="38" src="https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/jupyter/jupyter-original.svg">　<img alt="Anaconda" title="Anaconda" width="38" height="38" src="https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/anaconda/anaconda-original.svg">　<img alt="Gemini" title="Gemini" width="38" height="38" src="https://cdn.simpleicons.org/googlegemini">　<img alt="Groq" title="Groq" width="38" height="38" src="https://www.google.com/s2/favicons?domain=groq.com&sz=64">
<br><sub>NumPy · pandas · Matplotlib · Seaborn · scikit-learn · Jupyter · Anaconda · Gemini · Groq</sub></td></tr>
<tr><td width="148"><b>Developer tools</b></td><td>
<img alt="Git" title="Git" width="38" height="38" src="https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/git/git-original.svg">　<img alt="GitHub" title="GitHub" width="38" height="38" src="https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/github/github-original.svg">　<img alt="Postman" title="Postman" width="38" height="38" src="https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/postman/postman-original.svg">　<img alt="VS Code" title="VS Code" width="38" height="38" src="https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/vscode/vscode-original.svg">
<br><sub>Git · GitHub · Postman · VS Code</sub></td></tr>
<tr><td width="148"><b>Design &amp; video</b></td><td>
<img alt="Figma" title="Figma" width="38" height="38" src="https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/figma/figma-original.svg">　<img alt="After Effects" title="After Effects" width="38" height="38" src="https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/aftereffects/aftereffects-original.svg">　<img alt="Canva" title="Canva" width="38" height="38" src="https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/canva/canva-original.svg">
<br><sub>Figma · After Effects · Canva</sub></td></tr>
</table>

<details>
<summary><b>Where I use these tools</b></summary>

- **Web apps** · React Context, REST APIs, JWT, bcrypt and Multer for sign-in, bookings and image uploads.
- **Cloud** · EC2, S3 and IAM for AWS workshops at E Labs KIIT.
- **Data** · SQL, preprocessing, visualization and model evaluation. I’m exploring NLP and deep learning.
- **Creative work** · Video editing for GDG KIIT.

</details>

## `$ git log --oneline` · Professional experience

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/timeline-dark.svg">
  <img width="100%" src="assets/timeline-light.svg" alt="Career timeline">
</picture>

### Unified Mentor Pvt. Ltd. · Full Stack Web Development Intern

**May–August 2026** · Remote · Gurugram, Haryana

I developed **15+ REST endpoints** for concurrent customer bookings and fleet operations using the MERN stack. I implemented role-based access control, JWT session validation, and bcrypt password hashing. API query response times improved by **25%** during the internship.

### KIIT Kareer School · AI/ML Summer Intern

**June–July 2026** · KIIT School of Computer Applications (KSCA), Bhubaneswar

I built a single-page application with React, TypeScript, Vite, and Tailwind CSS. It renders PDFs in the browser, extracts skills from résumé text using NLP, and combines recommendations with a conversational interface to build personalized career roadmaps.

## `$ ls community/` · Beyond code

| Community | My contribution |
| --- | --- |
| **E Labs KIIT** | **Assistant Lead, Cloud Computing** · March 2026–present. I led hands-on AWS infrastructure workshops for 100+ peers. |
| **GDG KIIT** | **Organizing Committee** · January 2026–present. I handled media and outreach for *Breaking an LLM*, which drew 5,000+ registrations. |

## `$ cat highlights.txt`

- **6th out of 80+ teams** at Kaun Banega Codepati 2026 (Kinetex Lab × Notion). Team NovaStrike received a Certificate of Excellence and a medal.
- **AWS Academy Graduate** in Cloud Foundations

## `$ git stats` · GitHub analytics

**How much time passes between creation and the latest push?** The bottom chart groups repositories by the time between creation and the latest push, then lists the four longest spans. A long span can include quiet months and automated updates.

[Dashboard runs](https://github.com/suyashcsecore/suyashcsecore/actions/workflows/profile-analytics.yml) · [How the chart is built](https://github.com/suyashcsecore/suyashcsecore/blob/main/scripts/profile_stats.py)

<details>
<summary>How to read the numbers</summary>

A daily workflow is scheduled for 02:42 UTC. It covers public repositories I own and excludes forks. The chart groups those repositories by creation month over the last 12 calendar months, including the current month so far. Language counts use each repository’s primary language.

The 7, 30 and 90 day figures count distinct repositories with a push in each period. They include automated updates, and the periods overlap.

</details>

<a href="https://github.com/suyashcsecore?tab=repositories"><img width="100%" src="https://raw.githubusercontent.com/suyashcsecore/suyashcsecore/refs/heads/main/assets/activity.svg?v=span-chart" alt="Public repository totals, monthly creations, language counts, latest pushes and 7, 30 and 90 day push activity, plus creation-to-push spans"></a>



<p align="center">
<picture><source media="(prefers-color-scheme: dark)" srcset="https://streak-stats.demolab.com/?user=suyashcsecore&hide_border=true&background=0c131a&ring=57e6ae&fire=57e6ae&currStreakLabel=57e6ae&sideLabels=eff7ff&sideNums=eff7ff&currStreakNum=eff7ff&dates=eff7ff"><img width="560" src="https://streak-stats.demolab.com/?user=suyashcsecore&hide_border=true&background=f5faf9&ring=007854&fire=007854&currStreakLabel=007854&sideLabels=112639&sideNums=112639&currStreakNum=112639&dates=112639" alt="Contribution streak"></picture>
</p>

## `$ ./snake`

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/suyashcsecore/suyashcsecore/output/github-contribution-grid-snake-dark.svg" />
    <img width="100%" alt="Snake moving across Suyash’s GitHub contribution calendar" src="https://raw.githubusercontent.com/suyashcsecore/suyashcsecore/output/github-contribution-grid-snake.svg" />
  </picture>
</p>

## `$ contact --all`

Working on a developer tool, an AI feature or a cloud workshop? [Email me](mailto:suyashcsecore@gmail.com) or [connect on LinkedIn](https://linkedin.com/in/suyashmishra2006).

[GitHub](https://github.com/suyashcsecore) · [YouTube](https://youtube.com/@BlazygonX) · [Instagram](https://instagram.com/suyash_bx7)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/footer-dark.svg">
  <img width="100%" src="assets/footer-light.svg" alt="Thanks for stopping by.">
</picture>
