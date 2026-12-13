<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0f1e2e,45:1d4e6e,100:5d9cc4&height=200&section=header&text=Ananya%20Shukla&fontSize=54&fontColor=f0f6fb&fontAlignY=36&desc=AI%20%2F%20ML%20Research%20%C2%B7%20Computer%20Vision%20%C2%B7%20Document%20Forensics&descSize=17&descAlignY=58&descColor=c7dcea&animation=fadeIn" width="100%" alt="Ananya Shukla · AI / ML Research · Computer Vision · Document Forensics"/>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=500&size=18&duration=3000&pause=1500&color=9CC9E3&center=true&vCenter=true&width=640&lines=CSE+student+at+Manipal+University+Jaipur;Winter+Research+Intern+%40+IIIT+Allahabad;Working+on+computer+vision+%26+document+forensics">
  <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=500&size=18&duration=3000&pause=1500&color=1D4E6E&center=true&vCenter=true&width=640&lines=CSE+student+at+Manipal+University+Jaipur;Winter+Research+Intern+%40+IIIT+Allahabad;Working+on+computer+vision+%26+document+forensics" alt="CSE student at Manipal University Jaipur · Winter Research Intern @ IIIT Allahabad · Working on computer vision &amp; document forensics" />
</picture>

<br/>

[![LinkedIn](https://img.shields.io/badge/LinkedIn-shukla--ananya-1d4e6e?style=for-the-badge&logo=linkedin&logoColor=dbe7f0&labelColor=0f1e2e)](https://www.linkedin.com/in/shukla-ananya/)
[![ORCID](https://img.shields.io/badge/ORCID-0009--0004--9412--5580-4a8a7f?style=for-the-badge&logo=orcid&logoColor=dbe7f0&labelColor=0f1e2e)](https://orcid.org/0009-0004-9412-5580)
[![Email](https://img.shields.io/badge/Email-say%20hi-3d7ea6?style=for-the-badge&logo=gmail&logoColor=dbe7f0&labelColor=0f1e2e)](mailto:ananyashukla.0777@gmail.com)
<img src="https://komarev.com/ghpvc/?username=ananya-csai&style=for-the-badge&color=7a93ac&labelColor=0f1e2e&label=profile+views" alt="Profile views" />

</div>

<br/>

## <img src="https://raw.githubusercontent.com/Tarikul-Islam-Anik/Animated-Fluent-Emojis/master/Emojis/Hand%20gestures/Waving%20Hand.png" width="32" alt="wave" /> Hi, I'm Ananya

<img align="right" src="https://raw.githubusercontent.com/Tarikul-Islam-Anik/Animated-Fluent-Emojis/master/Emojis/Animals/Spouting%20Whale.png" width="135" alt="spouting whale" />

I'm in my third year of B.Tech CSE at Manipal University Jaipur. Most of what I work on is computer vision and document forensics, with some applied ML on the side. I care a lot about how a model is tested, not just how well it scores, so my projects usually come with baselines, controls and a fixed test plan. After my degree I want to do a master's or PhD in AI.

```yaml
now:       Winter Research Intern @ IIIT Allahabad
studying:  B.Tech CSE, Manipal University Jaipur (2024–2028)
interests: computer vision · document forensics · ML evaluation
open_to:   research collaborations, internships, paper discussions
```

**What I'm doing right now**

- 🔬 Setting up the first baselines for my face restoration study at IIIT Allahabad
- 📝 Getting the Aadhaar/PAN forgery paper ready for journal submission


## <img src="https://raw.githubusercontent.com/Tarikul-Islam-Anik/Animated-Fluent-Emojis/master/Emojis/Objects/Microscope.png" width="30" alt="microscope" /> Research

<table>
<tr>
<td width="50%" valign="top">

**[Structure-Aware Forgery Detection for Aadhaar & PAN](https://github.com/ananya-csai/aadhaar-pan-structure-aware)**
<br/><sub>with S. Phulwaria (equal contribution) & D. K. Saini · MUJ</sub>

![status](https://img.shields.io/badge/status-journal%20submission-3d7ea6?style=flat-square)

Can simple document rules (Aadhaar's Verhoeff checksum, PAN format rules) make a visual forgery detector better? With real OCR, the best setup raises recall on forged documents from **13.4% → 36.1%** at a 5% false-positive budget, and the gain held up on a fresh held-out set. A separate test shows that passing the checksum does **not** prove a document is genuine.

<sub>PyTorch · ResNet-50 · OCR · 10,800-image synthetic dataset</sub><br/>
<sub>📄 [paper](https://github.com/ananya-csai/aadhaar-pan-structure-aware/tree/main/paper) · 🖼️ [dataset samples](https://github.com/ananya-csai/aadhaar-pan-structure-aware/blob/main/docs/SAMPLES.md)</sub>

</td>
<td width="50%" valign="top">

**[Face Restoration for CCTV Face Detection](https://github.com/ananya-csai/face-restoration-cctv-detection)**
<br/><sub>Winter Research Intern @ IIIT Allahabad</sub>

![status](https://img.shields.io/badge/status-in%20progress-4a8a7f?style=flat-square)

Does restoring faces (GFPGAN, CodeFormer, DifFace) actually help a detector find faces in blurry CCTV-style footage, or does it just make the image bigger and invent fake faces? I compare against plain bicubic upscaling, audit false detections, and break results down by face size and type of damage.

<sub>RetinaFace · SCRFD · Real-ESRGAN · WIDER FACE · DARK FACE</sub><br/>
<sub>📄 [proposal](https://github.com/ananya-csai/face-restoration-cctv-detection/tree/main/docs/proposal) · 🧾 [protocol](https://github.com/ananya-csai/face-restoration-cctv-detection/blob/main/DECISIONS.md)</sub>

</td>
</tr>
<tr>
<td width="50%" valign="top">

**[Network Congestion Prediction for QoS](https://github.com/ananya-csai/congestion-prediction-qos)**
<br/><sub>with Dr. Praneet Saurabh · MUJ</sub>

![status](https://img.shields.io/badge/type-lab%20paper-5d7fa3?style=flat-square)

A Random Forest predicts which links will be congested in the next time window, using real Abilene and GÉANT traffic data (~59k traffic matrices). Those predictions then guide how traffic gets rerouted. I compare it against static, reactive and oracle routing, with ablations and Wilcoxon tests.

<sub>scikit-learn · NetworkX · pandas</sub>

</td>
<td width="50%" valign="top">

**[Game Theory of Online Ad Competition](https://github.com/ananya-csai/game-theoretic-simulations)**
<br/><sub>Course project · team of 5</sub>

![status](https://img.shields.io/badge/type-course%20project-7a93ac?style=flat-square)

Five models of how firms compete with ad budgets and ad auctions (Prisoner's Dilemma, Tullock contests, GSP/VCG, real-time bidding). Each model is solved exactly, checked by simulation and compared with published theory. Comes with an interactive dashboard.

<sub>Python · Streamlit · 20 passing tests</sub><br/>
<sub>📄 [report](https://github.com/ananya-csai/game-theoretic-simulations/blob/main/docs/Project_Report.pdf) · 📊 [slides](https://github.com/ananya-csai/game-theoretic-simulations/blob/main/docs/Presentation.pdf)</sub>

</td>
</tr>
</table>

<details>
<summary><b>📂 Earlier projects</b></summary>
<br/>

- **[Mental health prediction from text](https://github.com/ananya-csai/mental-health-prediction-nlp)**: spots signs of depression in social media posts using TF-IDF, Logistic Regression and Random Forest, with a Streamlit app.
- **[Student performance analysis](https://github.com/ananya-csai/student-performance-analysis)**: explores student data and predicts performance with pandas, seaborn and scikit-learn.

</details>

## <img src="https://raw.githubusercontent.com/Tarikul-Islam-Anik/Animated-Fluent-Emojis/master/Emojis/Objects/Hammer%20and%20Wrench.png" width="30" alt="tools" /> Toolkit

<div align="center">

<img src="https://skillicons.dev/icons?i=py,cpp,mysql,latex,pytorch,sklearn&theme=dark" alt="Python, C++, SQL, LaTeX, PyTorch, scikit-learn" />
<br/>
<img src="https://skillicons.dev/icons?i=git,github,linux,vscode,md&theme=dark" alt="Git, GitHub, Linux, VS Code, Markdown" />


![NumPy](https://img.shields.io/badge/NumPy-1d3a52?style=flat-square&logo=numpy&logoColor=9cc9e3)
![pandas](https://img.shields.io/badge/pandas-1d3a52?style=flat-square&logo=pandas&logoColor=9cc9e3)
![NetworkX](https://img.shields.io/badge/NetworkX-1d3a52?style=flat-square&logo=python&logoColor=9cc9e3)
![Matplotlib](https://img.shields.io/badge/Matplotlib-1d3a52?style=flat-square&logo=python&logoColor=9cc9e3)
![Streamlit](https://img.shields.io/badge/Streamlit-1d3a52?style=flat-square&logo=streamlit&logoColor=9cc9e3)
![Jupyter](https://img.shields.io/badge/Jupyter-1d3a52?style=flat-square&logo=jupyter&logoColor=9cc9e3)
![Colab](https://img.shields.io/badge/Colab-1d3a52?style=flat-square&logo=googlecolab&logoColor=9cc9e3)

</div>

## <img src="https://raw.githubusercontent.com/Tarikul-Islam-Anik/Animated-Fluent-Emojis/master/Emojis/Objects/Bar%20Chart.png" width="30" alt="chart" /> GitHub at a glance

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://github-readme-stats.vercel.app/api/top-langs/?username=ananya-csai&layout=compact&hide_border=true&langs_count=6&card_width=320&border_radius=12&bg_color=0f1e2e&title_color=9cc9e3&text_color=dbe7f0">
    <img src="https://github-readme-stats.vercel.app/api/top-langs/?username=ananya-csai&layout=compact&hide_border=true&langs_count=6&card_width=320&border_radius=12&bg_color=f4f8fb&title_color=1d4e6e&text_color=24384a" height="165" alt="Top languages" />
  </picture>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://github-readme-streak-stats.herokuapp.com/?user=ananya-csai&hide_border=true&border_radius=12&background=0F1E2E&stroke=1D4E6E&ring=3D7EA6&fire=9CC9E3&currStreakNum=F0F6FB&sideNums=9CC9E3&currStreakLabel=9CC9E3&sideLabels=DBE7F0&dates=7A93AC">
    <img src="https://github-readme-streak-stats.herokuapp.com/?user=ananya-csai&hide_border=true&border_radius=12&background=F4F8FB&stroke=9CC9E3&ring=3D7EA6&fire=1D4E6E&currStreakNum=0F1E2E&sideNums=1D4E6E&currStreakLabel=1D4E6E&sideLabels=24384A&dates=5D7FA3" height="165" alt="Contribution streak" />
  </picture>
</div>

<br/>

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/ananya-csai/ananya-csai/output/snake-dark.svg">
    <img src="https://raw.githubusercontent.com/ananya-csai/ananya-csai/output/snake-light.svg" width="100%" alt="Snake eating my contribution graph" />
  </picture>
</div>

## <img src="https://raw.githubusercontent.com/Tarikul-Islam-Anik/Animated-Fluent-Emojis/master/Emojis/Objects/Books.png" width="30" alt="books" /> A line I like

<div align="center">

*"Character is destiny."*<br/><sub>— Heraclitus</sub>

</div>

<div align="center">

<br/>

Thanks for stopping by! Happy to talk about vision, forensics or anything in these repos, just email me
<img src="https://raw.githubusercontent.com/Tarikul-Islam-Anik/Animated-Fluent-Emojis/master/Emojis/Smilies/Light%20Blue%20Heart.png" width="22" alt="light blue heart" />

<img src="https://raw.githubusercontent.com/Tarikul-Islam-Anik/Animated-Fluent-Emojis/master/Emojis/Animals/Tropical%20Fish.png" width="34" alt="fish" />
<img src="https://raw.githubusercontent.com/Tarikul-Islam-Anik/Animated-Fluent-Emojis/master/Emojis/Animals/Dolphin.png" width="34" alt="dolphin" />
<img src="https://raw.githubusercontent.com/Tarikul-Islam-Anik/Animated-Fluent-Emojis/master/Emojis/Animals/Otter.png" width="34" alt="otter" />

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:5d9cc4,55:1d4e6e,100:0f1e2e&height=110&section=footer" width="100%" alt=""/>

</div>
