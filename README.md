<picture>
  <source media="(prefers-reduced-motion: reduce) and (prefers-color-scheme: dark)" srcset="assets/portrait-still-dark.svg">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/portrait-still-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/portrait-pixel-dark.svg">
  <img width="100%" src="assets/portrait-pixel-light.svg" alt="Suyash Mishra • Full-stack Web Development, AI and AWS">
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

I’m **Suyash Mishra**, a B.Tech student in Computer Science and Engineering at KIIT, Bhubaneswar (Class of 2028). I am a Computer Science Engineering student with a passion for building technology that solves real-world problems. Currently, I am focused on Full-Stack Web Development, Artificial Intelligence, and Machine Learning, while strengthening my foundation in Data Structures & Algorithms in Java, Object-Oriented Programming, and Software Engineering.

I have experience working with C, C++, Java, Python, JavaScript, HTML, CSS, React, Node.js, Express.js, MongoDB, SQL, Git, and GitHub. In AI/ML, I have hands-on experience with NumPy, Pandas, Matplotlib, Seaborn, and Scikit-learn, along with concepts in supervised and unsupervised learning, data preprocessing, exploratory data analysis, and data visualization. I am also exploring Machine Learning (ML), Deep Learning (DL), and Natural Language Processing (NLP), including neural networks, text processing, and building intelligent, data-driven applications using Python.

Through academic and personal projects, I have developed practical knowledge of full-stack web development, REST APIs, JWT authentication, database integration, and responsive web applications. I enjoy building projects that combine intuitive user experiences with practical functionality, ranging from modern web applications to AI-powered solutions, machine learning models, and NLP-based applications.

Beyond academics, I actively participate in technical communities and events through organizations such as Google Developer Groups KIIT and E Labs KIIT. These experiences have helped me develop teamwork, leadership, communication, and problem-solving skills alongside my technical growth.

I am continuously learning and building in Web Development, AI/ML, NLP, Deep Learning, DSA, and Software Engineering, with a focus on gaining practical experience through hands-on projects, experimentation, and continuous learning.

Open to internships, collaborations, and meaningful conversations around technology, software development, Artificial Intelligence, Machine Learning, Deep Learning, and Natural Language Processing.

Outside my projects, I practice algorithms in Java and edit videos for GDG KIIT.

## `$ jshell` · Catch the bug 🐛

I wanted to close issue **#1**. Which issue did I actually close?

```java
var openIssues = new ArrayList<>(List.of(1, 42, 99));
openIssues.remove(1);
System.out.println(openIssues);
```

<details>
<summary><b>Reveal the output and the one-line fix</b></summary>

**Issue #42 disappeared.** The output is `[1, 99]`. Java treats the primitive `int` as a zero-based index, so `remove(1)` removes the second item.

To remove issue #1 by value, use `openIssues.remove(Integer.valueOf(1))` instead. That leaves `[42, 99]`.

</details>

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
| Understand a medical report | Generate an English summary and a Japanese translation of that summary from a text-based PDF. |
| Find a hospital | Search OpenStreetMap data for hospitals and open a selected location in Google Maps. |
| Sort household waste | Take a photo and get a sorting suggestion from a Qwen model via Groq. |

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
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/wheelio-night-still.svg">
  <img width="100%" src="assets/wheelio-night.svg?v=e80faa8" alt="A mint coupe driving past a city skyline at dusk">
</picture>

### [Wheelio](https://github.com/suyashcsecore/wheelio_1) · [Live demo ↗](https://wheelio-frontend.vercel.app/)

Customers can request cars for specific dates. Fleet owners can manage their listings and see revenue from confirmed bookings. I built date-overlap checks and optimized car photos with ImageKit.

`React` · `Express` · `MongoDB` · `JWT` · `ImageKit`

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
<tr><td width="165"><b>Languages</b></td><td><img src="https://skillicons.dev/icons?i=java,python,js,ts,c,cpp,bash&theme=dark" width="322" alt="Java · Python · JavaScript · TypeScript · C · C++ · Bash"><br><sub>Java · Python · JavaScript · TypeScript · C · C++ · Bash · SQL · Markdown</sub></td></tr>
<tr><td width="165"><b>Frontend</b></td><td><img src="https://skillicons.dev/icons?i=react,redux,vite,tailwind,html,css&theme=dark" width="276" alt="React · Redux · Vite · Tailwind · HTML · CSS"><br><sub>React · Redux · Vite · Tailwind · HTML · CSS · Axios · React Router · Context API · React Hook Form · Framer Motion</sub></td></tr>
<tr><td width="165"><b>Backend</b></td><td><img src="https://skillicons.dev/icons?i=nodejs,express,npm&theme=dark" width="138" alt="Node.js · Express · npm"><br><sub>Node.js · Express · npm · REST APIs · JWT · bcrypt · Clerk · Multer · Nodemon · ImageKit</sub></td></tr>
<tr><td width="165"><b>Databases</b></td><td><img src="https://skillicons.dev/icons?i=mongodb,mysql,sqlite,supabase,firebase&theme=dark" width="230" alt="MongoDB · MySQL · SQLite · Supabase · Firebase"><br><sub>MongoDB · MySQL · SQLite · Supabase · Firebase · Mongoose</sub></td></tr>
<tr><td width="165"><b>Cloud &amp; hosting</b></td><td><img src="https://skillicons.dev/icons?i=aws,vercel,netlify,linux&theme=dark" width="184" alt="AWS · Vercel · Netlify · Linux"><br><sub>AWS · Vercel · Netlify · Linux · EC2 · S3 · IAM · Render</sub></td></tr>
<tr><td width="165"><b>AI &amp; data</b></td><td><img src="https://skillicons.dev/icons?i=py,anaconda,sklearn&theme=dark" width="138" alt="Python · Anaconda · scikit-learn"><br><sub>Python · Anaconda · scikit-learn · NumPy · pandas · Matplotlib · Seaborn · Jupyter · NLP · Deep learning · Gemini · Groq</sub></td></tr>
<tr><td width="165"><b>Developer tools</b></td><td><img src="https://skillicons.dev/icons?i=git,github,postman,vscode&theme=dark" width="184" alt="Git · GitHub · Postman · VS Code"><br><sub>Git · GitHub · Postman · VS Code · API testing · Bash scripting</sub></td></tr>
<tr><td width="165"><b>Design &amp; video</b></td><td><img src="https://skillicons.dev/icons?i=figma,ae&theme=dark" width="92" alt="Figma · After Effects"><br><sub>Figma · After Effects · Canva · Video editing at GDG KIIT</sub></td></tr>
</table>

## `$ git log --oneline`

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/timeline-dark.svg">
  <img width="100%" src="assets/timeline-light.svg" alt="Career timeline">
</picture>

<details><summary>Read experience as text</summary>

- **Jun–Jul 2026 · KIIT Kareer School** — Built an NLP recommendation system as an AI/ML summer intern at KIIT School of Computer Applications.
- **May–Aug 2026 · Unified Mentor Pvt. Ltd.** — Built 15+ REST endpoints for vehicle rentals as a remote full-stack web development intern.
- **Mar 2026–present · E Labs KIIT** — Led AWS workshops for 100+ students as cloud computing assistant lead.
- **Jan 2026–present · GDG KIIT** — Handled media and outreach for *Breaking an LLM* (5,000+ registrations).

</details>

## `$ ls community/` · Beyond code

| Community | My contribution |
| --- | --- |
| **E Labs KIIT** | As cloud computing assistant lead, I ran hands-on AWS workshops for 100+ students. |
| **GDG KIIT** | I worked on media and outreach for *Breaking an LLM*, which drew 5,000+ registrations. |

## `$ cat highlights.txt`

- **6th out of 80+ teams** at Kaun Banega Codepati 2026 with Team NovaStrike
- **AWS Academy Graduate** in Cloud Foundations

## `$ git stats` · GitHub analytics

[Dashboard runs](https://github.com/suyashcsecore/suyashcsecore/actions/workflows/profile-analytics.yml) · [How the chart is built](https://github.com/suyashcsecore/suyashcsecore/blob/main/scripts/profile_stats.py)

<details>
<summary>How to read the numbers</summary>

A daily workflow is scheduled for 02:42 UTC. It covers public repositories I own and excludes forks. The chart groups those repositories by creation month over the last 12 calendar months, including the current month so far. Language counts use each repository’s primary language.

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
