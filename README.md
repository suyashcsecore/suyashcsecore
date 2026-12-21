<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/sm-horizon-still.svg">
  <img width="100%" src="assets/sm-horizon.svg" alt="Suyash Mishra · KIIT CSE 2028 · Bhubaneswar · Full-stack web and AI/ML · Open to internships and collaborations">
</picture>

<p align="center">
<a href="https://linkedin.com/in/suyashmishra2006"><img src="https://img.shields.io/badge/LinkedIn-Suyash_Mishra-14755C?style=flat-square&labelColor=15212b" alt="LinkedIn"></a>
<a href="mailto:suyashcsecore@gmail.com"><img alt="Email Suyash" src="https://img.shields.io/badge/Email-Contact-14755C?style=flat-square&labelColor=15212b&logo=gmail&logoColor=white"></a>
<img alt="GitHub followers" src="https://img.shields.io/github/followers/suyashcsecore?style=flat-square&labelColor=15212b&color=14755C&logo=github">
<img src="https://komarev.com/ghpvc/?username=suyashcsecore&style=flat-square&color=14755C&label=visitors" alt="Profile visits">
</p>

<p align="center">
  <a href="#-ls-projects--featured-work">Projects</a>　·　<a href="#-cat-stacktxt--tech-stack">Stack</a>　·　<a href="#-git-log---oneline--professional-experience">Experience</a>　·　<a href="#-git-stats--github-analytics">Analytics</a>　·　<a href="#-contact---all">Contact</a>
</p>

## `$ whoami` · Professional summary

I’m **Suyash Mishra**, a B.Tech Computer Science and Engineering student at **KIIT, Bhubaneswar (Class of 2028)**. I build full-stack web apps and explore AI and machine learning. Two problems I’ve worked on are preventing double bookings in Wheelio and helping students read medical reports in another language through Konnichiwa Japan.

I use **React, Node.js, Express and MongoDB** to build responsive interfaces and REST APIs with JWT authentication. In **Python**, I clean and visualize data, train models with scikit-learn and experiment with neural networks and natural language processing.

I practice data structures, algorithms and object-oriented design in **Java**, run cloud workshops with **E Labs KIIT** and edit videos for **GDG KIIT**.

**Open to internships and collaborations** in software engineering and AI/ML. [Get in touch ↗](mailto:suyashcsecore@gmail.com)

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

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/stack-studio-still.svg">
  <img width="100%" src="assets/stack-studio.svg" alt="Languages, frontend, backend, databases, AI and cloud tools. Expand below for the full stack.">
</picture>

<details>
<summary><b>All technologies, libraries and creative tools</b></summary>

<table>
<tr><td width="165"><b>Languages</b></td><td><img src="https://skillicons.dev/icons?i=java,python,js,ts,c,cpp,bash&theme=dark" width="322" alt="Java · Python · JavaScript · TypeScript · C · C++ · Bash"><br><sub>Java · Python · JavaScript · TypeScript · C · C++ · Bash · SQL · Markdown</sub></td></tr>
<tr><td width="165"><b>Frontend</b></td><td><img src="https://skillicons.dev/icons?i=react,redux,vite,tailwind,html,css&theme=dark" width="276" alt="React · Redux · Vite · Tailwind · HTML · CSS"><br><sub>React · Redux · Vite · Tailwind · HTML · CSS · Axios · React Router · Context API · React Hook Form · Framer Motion</sub></td></tr>
<tr><td width="165"><b>Backend</b></td><td><img src="https://skillicons.dev/icons?i=nodejs,express,npm&theme=dark" width="138" alt="Node.js · Express · npm"><br><sub>Node.js · Express · npm · REST APIs · JWT · bcrypt · Clerk · Multer · Nodemon · ImageKit</sub></td></tr>
<tr><td width="165"><b>Databases</b></td><td><img src="https://skillicons.dev/icons?i=mongodb,mysql,sqlite,supabase,firebase&theme=dark" width="230" alt="MongoDB · MySQL · SQLite · Supabase · Firebase"><br><sub>MongoDB · MySQL · SQLite · Supabase · Firebase · Mongoose</sub></td></tr>
<tr><td width="165"><b>Cloud &amp; hosting</b></td><td><img src="https://skillicons.dev/icons?i=aws,vercel,netlify,linux&theme=dark" width="184" alt="AWS · Vercel · Netlify · Linux"><br><sub>AWS · Vercel · Netlify · Linux · EC2 · S3 · IAM · Render</sub></td></tr>
<tr><td width="165"><b>AI &amp; data</b></td><td><img src="https://skillicons.dev/icons?i=py,anaconda,sklearn&theme=dark" width="138" alt="Python · Anaconda · scikit-learn"><br><sub>Python · Anaconda · scikit-learn · NumPy · pandas · Matplotlib · Seaborn · Jupyter · NLP · Deep learning · Gemini · Groq</sub></td></tr>
<tr><td width="165"><b>Developer tools</b></td><td><img src="https://skillicons.dev/icons?i=git,github,postman,vscode&theme=dark" width="184" alt="Git · GitHub · Postman · VS Code"><br><sub>Git · GitHub · Postman · VS Code · API testing · Bash scripting</sub></td></tr>
<tr><td width="165"><b>Design &amp; video</b></td><td><img src="https://skillicons.dev/icons?i=figma,ae&theme=dark" width="92" alt="Figma · After Effects"><br><sub>Figma · After Effects · Canva · Video editing at GDG KIIT</sub></td></tr>
</table>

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
