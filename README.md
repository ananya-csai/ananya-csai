<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0d1117,50:1a1a2e,100:0f3460&height=190&section=header&text=Ananya%20Shukla&fontSize=52&fontColor=58a6ff&fontAlignY=38&desc=AI%20%2F%20ML%20Research%20%C2%B7%20Computer%20Vision%20%C2%B7%20Document%20Forensics&descSize=17&descAlignY=60&descColor=8b949e&animation=fadeIn" width="100%"/>

<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=500&size=17&duration=3000&pause=1500&color=58A6FF&center=true&vCenter=true&width=640&lines=CSE+student+at+Manipal+University+Jaipur;Research+intern+at+CVBL%2C+IIIT+Allahabad;Working+on+computer+vision+%26+document+forensics" alt="Typing intro" />

<br/>

[![LinkedIn](https://img.shields.io/badge/LinkedIn-shukla--ananya-0A66C2?style=flat-square&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/shukla-ananya/)
[![ORCID](https://img.shields.io/badge/ORCID-0009--0004--9412--5580-A6CE39?style=flat-square&logo=orcid&logoColor=white)](https://orcid.org/0009-0004-9412-5580)
[![Email](https://img.shields.io/badge/Email-ananyashukla.0777-EA4335?style=flat-square&logo=gmail&logoColor=white)](mailto:ananyashukla.0777@gmail.com)
![Profile views](https://komarev.com/ghpvc/?username=ananya-csai&style=flat-square&color=58a6ff&label=profile+views)

</div>

---

### About me

Hi, I'm Ananya 👋 I'm in my third year of B.Tech CSE at Manipal University Jaipur. Most of what I work on is computer vision and document forensics, with some applied ML on the side. I care a lot about how a model is tested, not just how well it scores, so my projects usually come with baselines, controls and a fixed test plan. After my degree I want to do a master's or PhD in AI.

```yaml
now:       winter research internship, Computer Vision & Biometrics Lab (CVBL), IIIT Allahabad
studying:  B.Tech CSE, Manipal University Jaipur (2024–2028)
interests: computer vision · document forensics · ML evaluation
open_to:   research collaborations, internships, paper discussions
```

**What I'm doing right now**

- 🔬 Setting up the first baselines for my face restoration study at CVBL
- 📝 Getting the Aadhaar/PAN forgery paper ready for journal submission

---

### Research

<table>
<tr>
<td width="50%" valign="top">

**[Structure-Aware Forgery Detection for Aadhaar & PAN](https://github.com/ananya-csai/aadhaar-pan-structure-aware)**
<br/><sub>with S. Phulwaria (equal contribution) & D. K. Saini · MUJ</sub>

![status](https://img.shields.io/badge/status-journal%20submission-58a6ff?style=flat-square)

Can simple document rules (Aadhaar's Verhoeff checksum, PAN format rules) make a visual forgery detector better? With real OCR, adding them raises recall on forged documents from **13.4% → 36.1%** at a 5% false-positive budget. A separate test shows that passing the checksum does **not** prove a document is genuine.

<sub>PyTorch · ResNet-50 · OCR · 10,800-image synthetic dataset</sub><br/>
<sub>📄 [paper](https://github.com/ananya-csai/aadhaar-pan-structure-aware/tree/main/paper) · 🖼️ [dataset samples](https://github.com/ananya-csai/aadhaar-pan-structure-aware/blob/main/docs/SAMPLES.md)</sub>

</td>
<td width="50%" valign="top">

**[Face Restoration for CCTV Face Detection](https://github.com/ananya-csai/face-restoration-cctv-detection)**
<br/><sub>Research internship · CVBL, IIIT Allahabad</sub>

![status](https://img.shields.io/badge/status-in%20progress-f0883e?style=flat-square)

Does restoring faces (GFPGAN, CodeFormer, DifFace) actually help a detector find faces in blurry CCTV-style footage, or does it just make the image bigger and invent fake faces? I compare against plain bicubic upscaling, audit false detections, and break results down by face size and type of damage.

<sub>RetinaFace · SCRFD · Real-ESRGAN · WIDER FACE · DARK FACE</sub><br/>
<sub>📄 [proposal](https://github.com/ananya-csai/face-restoration-cctv-detection/tree/main/docs/proposal) · 🧾 [protocol](https://github.com/ananya-csai/face-restoration-cctv-detection/blob/main/DECISIONS.md)</sub>

</td>
</tr>
<tr>
<td width="50%" valign="top">

**[Network Congestion Prediction for QoS](https://github.com/ananya-csai/congestion-prediction-qos)**
<br/><sub>with Dr. Praneet Saurabh · MUJ</sub>

![status](https://img.shields.io/badge/type-lab%20paper-8b949e?style=flat-square)

A Random Forest predicts which links will be congested in the next time window, using real Abilene and GÉANT traffic data (~59k traffic matrices). Those predictions then guide how traffic gets rerouted. I compare it against static, reactive and oracle routing, with ablations and Wilcoxon tests.

<sub>scikit-learn · NetworkX · pandas</sub>

</td>
<td width="50%" valign="top">

**[Game Theory of Online Ad Competition](https://github.com/ananya-csai/game-theoretic-simulations)**
<br/><sub>Course project · team of 5</sub>

![status](https://img.shields.io/badge/type-course%20project-8b949e?style=flat-square)

Five models of how firms compete with ad budgets and ad auctions (Prisoner's Dilemma, Tullock contests, GSP/VCG, real-time bidding). Each model is solved exactly, checked by simulation and compared with published theory. Comes with an interactive dashboard.

<sub>Python · Streamlit · 20 passing tests</sub><br/>
<sub>📄 [report](https://github.com/ananya-csai/game-theoretic-simulations/blob/main/docs/Project_Report.pdf) · 📊 [slides](https://github.com/ananya-csai/game-theoretic-simulations/blob/main/docs/Presentation.pdf)</sub>

</td>
</tr>
</table>

<details>
<summary><b>Earlier projects</b></summary>
<br/>

- **[Mental health prediction from text](https://github.com/ananya-csai/mental-health-prediction-nlp)**: spots signs of depression in social media posts using TF-IDF, Logistic Regression and Random Forest, with a Streamlit app.
- **[Student performance analysis](https://github.com/ananya-csai/student-performance-analysis)**: explores student data and predicts performance with pandas, seaborn and scikit-learn.

</details>

---

### Toolkit

<div align="center">

**Languages**<br/>
![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![C++](https://img.shields.io/badge/C++-00599C?style=flat-square&logo=cplusplus&logoColor=white)
![SQL](https://img.shields.io/badge/SQL-4479A1?style=flat-square&logo=mysql&logoColor=white)
![LaTeX](https://img.shields.io/badge/LaTeX-008080?style=flat-square&logo=latex&logoColor=white)

**ML & data**<br/>
![PyTorch](https://img.shields.io/badge/PyTorch-EE4C2C?style=flat-square&logo=pytorch&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?style=flat-square&logo=scikit-learn&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-013243?style=flat-square&logo=numpy&logoColor=white)
![pandas](https://img.shields.io/badge/pandas-150458?style=flat-square&logo=pandas&logoColor=white)
![NetworkX](https://img.shields.io/badge/NetworkX-2C5BB4?style=flat-square&logo=python&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-11557C?style=flat-square&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=flat-square&logo=streamlit&logoColor=white)

**Tools**<br/>
![Jupyter](https://img.shields.io/badge/Jupyter-F37626?style=flat-square&logo=jupyter&logoColor=white)
![Colab](https://img.shields.io/badge/Colab-F9AB00?style=flat-square&logo=googlecolab&logoColor=white)
![Git](https://img.shields.io/badge/Git-F05032?style=flat-square&logo=git&logoColor=white)
![Linux](https://img.shields.io/badge/Linux-FCC624?style=flat-square&logo=linux&logoColor=black)
![VS Code](https://img.shields.io/badge/VS%20Code-007ACC?style=flat-square&logo=visualstudiocode&logoColor=white)

</div>

---

### GitHub at a glance

<div align="center">
  <img src="https://github-readme-stats.vercel.app/api?username=ananya-csai&show_icons=true&theme=github_dark&hide_border=true&hide_rank=true&hide=stars,issues,contribs&include_all_commits=true&count_private=true&title_color=58a6ff&icon_color=58a6ff&text_color=c9d1d9&bg_color=0d1117&card_width=360" height="165" />
  <img src="https://github-readme-stats.vercel.app/api/top-langs/?username=ananya-csai&layout=compact&theme=github_dark&hide_border=true&title_color=58a6ff&text_color=c9d1d9&bg_color=0d1117&langs_count=6&card_width=320" height="165" />
</div>

<br/>

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/ananya-csai/ananya-csai/output/snake-dark.svg">
    <img src="https://raw.githubusercontent.com/ananya-csai/ananya-csai/output/snake-light.svg" width="100%" alt="Snake eating my contribution graph" />
  </picture>
</div>

<div align="center">

<br/>

<sub>Happy to talk about vision, forensics, evaluation design or anything in these repos. Just email me.</sub>

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0f3460,50:1a1a2e,100:0d1117&height=100&section=footer" width="100%"/>

</div>
