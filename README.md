<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img width="100%" src="assets/banner-light.svg" alt="Suyash Mishra • Full-stack engineering, AI and AWS">
</picture>

<p align="center">
<a href="https://linkedin.com/in/suyashmishra2006"><img src="https://img.shields.io/badge/LinkedIn-Suyash_Mishra-14755C?style=flat-square&labelColor=15212b" alt="LinkedIn"></a>
<a href="mailto:suyashcsecore@gmail.com"><img alt="Email Suyash" src="https://img.shields.io/badge/Email-Contact-14755C?style=flat-square&labelColor=15212b&logo=gmail&logoColor=white"></a>
<img alt="GitHub followers" src="https://img.shields.io/github/followers/suyashcsecore?style=flat-square&labelColor=15212b&color=14755C&logo=github">
<img src="https://komarev.com/ghpvc/?username=suyashcsecore&style=flat-square&color=14755C&label=visitors" alt="Profile visits">
</p>

<p align="center">
  <a href="#-ls-projects--featured-work">Projects</a>　·　<a href="#-cat-stacktxt--tech-stack">Stack</a>　·　<a href="#-git-log---oneline">Experience</a>　·　<a href="#-git-stats--github-analytics">Analytics</a>　·　<a href="#-contact---all">Contact</a>
</p>

## `$ whoami`

I’m **Suyash Mishra**, a B.Tech CSE student at KIIT in Bhubaneswar, graduating in 2028. I build web apps with TypeScript and the MERN stack. My recent work combines document translation, computer vision and interactive maps to help people settling in Japan.

Outside my projects, I practice algorithms in Java and edit videos for GDG KIIT.

## `$ git shortlog` · Engineering highlights

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/impact-still.svg">
  <img width="100%" src="assets/impact.svg?v=e80faa8" alt="15+ rental API endpoints, 60% smaller Wheelio image payloads and 100+ AWS workshop attendees">
</picture>

## `$ ls projects/` · Featured work

<picture>
  <source media="(prefers-reduced-motion: reduce) and (prefers-color-scheme: dark)" srcset="assets/japan-dark-still.svg">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/japan-light-still.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/japan-dark.svg?v=e80faa8">
  <img src="assets/japan-light.svg?v=e80faa8" width="100%" alt="Mount Fuji at sunrise with a train crossing the foreground">
</picture>

### [Konnichiwa Japan](https://github.com/suyashcsecore/Konnichiwa_Japan) · [Live demo ↗](https://konnichiwa-japan-full.vercel.app/)

**34th out of 575+ teams** · Smart India Hackathon 2026, KIIT internal selection · Team TechTitans

We built this guide for KIIT students moving to Japan for study or work. Alongside Japanese lessons and paperwork guides, it helps students handle three everyday tasks.

| Task | How it works |
| --- | --- |
| Read a medical record | Upload a multi-page PDF to extract and translate the text with Gemini. |
| Find a hospital | Explore nearby hospitals on an interactive OpenStreetMap map. |
| Sort household waste | Take a photo and get a sorting suggestion from a vision model running on Groq. |

`React` · `Node.js` · `Express` · `MongoDB` · `Clerk` · `Gemini` · `Groq`

<details>
<summary><b>Under the hood · How a medical PDF gets translated</b></summary>

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/translation-still.svg">
  <img width="100%" src="assets/translation.svg?v=e80faa8" alt="PDF-Parse extracts text from a medical PDF and Gemini translates it for the reader.">
</picture>

I split the work into two steps. PDF-Parse reads the text across pages, then Gemini structures and translates it. That separation makes it easier to check whether a missing passage was lost during extraction or translation.

[Explore the source](https://github.com/suyashcsecore/Konnichiwa_Japan) · [Try the app](https://konnichiwa-japan-full.vercel.app/)

</details>

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/wheelio-night-still.svg">
  <img width="100%" src="assets/wheelio-night.svg?v=e80faa8" alt="A mint coupe driving past a city skyline at dusk">
</picture>

### [Wheelio](https://github.com/suyashcsecore/wheelio_1) · [Live demo ↗](https://wheelio-frontend.vercel.app/)

Customers can reserve cars while fleet owners track availability and revenue. I added checks to prevent overlapping bookings and reduced image payloads by **60%** with ImageKit.

`React` · `Express` · `MongoDB` · `JWT` · `ImageKit`

<details>
<summary><b>Under the hood · What counts as a double booking?</b></summary>

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/booking-still.svg">
  <img width="100%" src="assets/booking.svg?v=e80faa8" alt="For a car booked from 10 to noon, an 11 to 1 request overlaps, while a 1 to 3 request is free.">
</picture>

For the same car, a request from **11 AM to 1 PM** conflicts with a **10 AM to noon** rental even though the start times differ. I check the requested time range against existing bookings.

A separate performance win came from the vehicle photos. I used Multer for uploads and ImageKit for compression, reducing image payloads by **60%**.

[Explore the source](https://github.com/suyashcsecore/wheelio_1) · [Try the app](https://wheelio-frontend.vercel.app/)

</details>

## `$ cat stack.txt` · Tech stack

<table>
<tr><td width="165"><b>Languages</b></td><td><img src="https://skillicons.dev/icons?i=java,python,js,ts,c,cpp,bash&theme=dark" width="322" alt="Java · Python · JavaScript · TypeScript · C · C++ · Bash"><br><sub>Java · Python · JavaScript · TypeScript · C · C++ · Bash · SQL · Markdown</sub></td></tr>
<tr><td width="165"><b>Frontend</b></td><td><img src="https://skillicons.dev/icons?i=react,redux,vite,tailwind,html,css&theme=dark" width="276" alt="React · Redux · Vite · Tailwind · HTML · CSS"><br><sub>React · Redux · Vite · Tailwind · HTML · CSS · React Router · Context API · React Hook Form · Framer Motion</sub></td></tr>
<tr><td width="165"><b>Backend</b></td><td><img src="https://skillicons.dev/icons?i=nodejs,express,npm&theme=dark" width="138" alt="Node.js · Express · npm"><br><sub>Node.js · Express · npm · REST APIs · JWT · bcrypt · Clerk · Axios · Multer · Nodemon</sub></td></tr>
<tr><td width="165"><b>Databases</b></td><td><img src="https://skillicons.dev/icons?i=mongodb,mysql,sqlite,supabase,firebase&theme=dark" width="230" alt="MongoDB · MySQL · SQLite · Supabase · Firebase"><br><sub>MongoDB · MySQL · SQLite · Supabase · Firebase · Mongoose · ImageKit</sub></td></tr>
<tr><td width="165"><b>Cloud &amp; hosting</b></td><td><img src="https://skillicons.dev/icons?i=aws,vercel,netlify,linux&theme=dark" width="184" alt="AWS · Vercel · Netlify · Linux"><br><sub>AWS · Vercel · Netlify · Linux · EC2 · S3 · IAM · Render · AWS Academy Cloud Foundations</sub></td></tr>
<tr><td width="165"><b>AI &amp; data</b></td><td><img src="https://skillicons.dev/icons?i=py,anaconda,sklearn&theme=dark" width="138" alt="Python · Anaconda · scikit-learn"><br><sub>Python · Anaconda · scikit-learn · NumPy · pandas · Matplotlib · Seaborn · Jupyter · NLP · Gemini · Groq</sub></td></tr>
<tr><td width="165"><b>Developer tools</b></td><td><img src="https://skillicons.dev/icons?i=git,github,postman,vscode&theme=dark" width="184" alt="Git · GitHub · Postman · VS Code"><br><sub>Git · GitHub · Postman · VS Code · API testing · Bash scripting</sub></td></tr>
<tr><td width="165"><b>Design &amp; video</b></td><td><img src="https://skillicons.dev/icons?i=figma,ae&theme=dark" width="92" alt="Figma · After Effects"><br><sub>Figma · After Effects · Canva · Video editing at GDG KIIT</sub></td></tr>
</table>

## `$ git log --oneline`

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/timeline-dark.svg">
  <img width="100%" src="assets/timeline-light.svg" alt="Career timeline">
</picture>

<details><summary>Read experience as text</summary>

- **Jun–Jul 2026 · KIIT Kareer School** — Built an NLP recommendation system as an AI/ML intern.
- **May–Aug 2026 · Unified Mentor** — Built 15+ REST endpoints as a full-stack intern.
- **Mar 2026–present · E Labs KIIT** — Led AWS workshops for 100+ students as cloud computing assistant lead.
- **Jan 2026–present · GDG KIIT** — Handled media and outreach for *Breaking an LLM* (5,000+ registrations).

</details>

## `$ ls community/` · Beyond code

| Community | My contribution |
| --- | --- |
| **E Labs KIIT** | As cloud computing assistant lead, I ran hands-on AWS workshops for 100+ students. |
| **GDG KIIT** | I worked on video, media and outreach for *Breaking an LLM*, which drew 5,000+ registrations. |

## `$ cat highlights.txt`

- **6th of 80+ teams** at Kaun Banega Codepati with Team NovaStrike
- **AWS Academy Graduate** in Cloud Foundations
- **9.20/10 CGPA** in Computer Science and Engineering

## `$ git stats` · GitHub analytics

[Dashboard runs](https://github.com/suyashcsecore/suyashcsecore/actions/workflows/profile-analytics.yml) · [How the chart is built](https://github.com/suyashcsecore/suyashcsecore/blob/main/scripts/profile_stats.py)

<details>
<summary>How to read the numbers</summary>

The dashboard refreshes daily in UTC. It covers public repositories I own and excludes forks. The chart groups those repositories by creation month, including the current month so far. Language counts use each repository’s primary language.

The 7, 30 and 90 day figures count distinct repositories with a push in each period. They include automated updates, and the periods overlap.

</details>

<a href="https://github.com/suyashcsecore?tab=repositories"><img width="100%" src="./assets/activity.svg" alt="Public repository totals, monthly creations, language counts, latest pushes and 7, 30 and 90 day push activity"></a>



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
