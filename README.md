<!-- ================================================================ -->
<!-- SOCVORA — CYBERSECURITY GITHUB PROFILE README                    -->
<!-- Edit `profile.config.json` & run `python scripts/generate_assets.py` -->
<!-- to regenerate all custom SVG banners cleanly.                    -->
<!-- ================================================================ -->

<div align="center">
  <a href="https://nullserse.pages.dev/member/socvora">
    <img src="svg/hero-banner.svg" width="100%" alt="SOCVORA — Lê Trung Kiên | SOC Analyst & Blue Team" />
  </a>
</div>

<br />

<!-- QUICK CONNECT BAR -->
<div align="center">
  <a href="https://nullserse.pages.dev/member/socvora"><img src="https://img.shields.io/badge/DOSSIER-NULLSERSE-00E5FF?style=for-the-badge&logo=shield&logoColor=040811&labelColor=081224" alt="NULLSERSE Dossier" /></a>
  <a href="https://github.com/socvora"><img src="https://img.shields.io/badge/GITHUB-SOCVORA-3B82F6?style=for-the-badge&logo=github&logoColor=white&labelColor=081224" alt="GitHub" /></a>
  <a href="https://www.linkedin.com/in/socvora-undefined-088952442"><img src="https://img.shields.io/badge/LINKEDIN-CONNECT-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white&labelColor=081224" alt="LinkedIn" /></a>
  <a href="https://t.me/SOCVORA"><img src="https://img.shields.io/badge/TELEGRAM-@SOCVORA-26A5E4?style=for-the-badge&logo=telegram&logoColor=white&labelColor=081224" alt="Telegram" /></a>
  <a href="https://discord.com/users/1533051561712947252"><img src="https://img.shields.io/badge/DISCORD-OPERATIVE-5865F2?style=for-the-badge&logo=discord&logoColor=white&labelColor=081224" alt="Discord" /></a>
  <a href="mailto:socvora@gmail.com"><img src="https://img.shields.io/badge/EMAIL-SOCVORA@GMAIL.COM-F43F5E?style=for-the-badge&logo=gmail&logoColor=white&labelColor=081224" alt="Email" /></a>
</div>

<br />

<div align="center">
  <img src="svg/divider.svg" width="100%" alt="divider" />
</div>

<br />

## `01 //` Operative Dossier

<div align="center">
  <img src="svg/terminal-whoami.svg" width="100%" alt="SOCVORA Terminal Dossier" />
</div>

<br />

> **Security Analyst in training · Blue Team Defender · Vulnerability Researcher**  
> Studying **Network Security** at **Vietnam-Korea University of Information and Communication Technology (VKU)** (`2024 – 2029`).  
> Actively competing with **VKU.Null4ce**, **Team Null4ce**, and **Team NullSector** under the **NULLSERSE** cyber defense lab.

<br />

<div align="center">
  <img src="svg/divider.svg" width="100%" alt="divider" />
</div>

<br />

## `02 //` Vulnerability Research — `CVE-2026-147144`

<div align="center">
  <a href="https://wpscan.com/vulnerability/0f5322a4-f5e4-4079-b689-caeb755ffeb9">
    <img src="svg/cve-spotlight.svg" width="100%" alt="CVE-2026-147144 Stored XSS Advisory" />
  </a>
</div>

<br />

<div align="center">
  <a href="https://wpscan.com/vulnerability/0f5322a4-f5e4-4079-b689-caeb755ffeb9">
    <img src="https://img.shields.io/badge/WPScan_Advisory-CVE--2026--147144-F43F5E?style=for-the-badge&logo=wordpress&logoColor=white&labelColor=081224" alt="WPScan Advisory" />
  </a>
  &nbsp;
  <a href="https://nullserse.pages.dev/posts/cve-2026-147144-stored-xss-in-sizor-product-size-chart-for-woocommerce">
    <img src="https://img.shields.io/badge/Read_Full_Writeup-NULLSERSE_Blog-00E5FF?style=for-the-badge&logo=gitbook&logoColor=040811&labelColor=081224" alt="Read Full Writeup" />
  </a>
</div>

- **Vulnerability:** Stored Cross-Site Scripting (XSS) — `CVSS 6.8 (Medium)`
- **Affected Product:** Sizor Product Size Chart for WooCommerce `<= 2.1.6` *(patched in `2.1.7`)*
- **Root Cause:** Insufficient authorization checks allowed Author-level users to inject unsanitized column class attributes containing event handlers into the size chart designer, executing arbitrary JavaScript when administrators interacted with the chart.
- **Verification:** Reproduced in a controlled lab environment, verified against patched `2.1.7`, responsibly disclosed to WPScan (`#67174`).

<br />

<div align="center">
  <img src="svg/divider.svg" width="100%" alt="divider" />
</div>

<br />

## `03 //` Featured Defense Project

### [`socvora/mini-soc-platform`](https://github.com/socvora/mini-soc-platform)

> Lightweight, **zero-dependency Python Mini-SOC platform** unifying **Wazuh SIEM/HIDS** and **Suricata NIDS** telemetry with durable outbox ingestion, multi-step correlation, **SHA-256** evidence tracking, and TTL-based **nftables** active response.

<p>
  <img src="https://img.shields.io/badge/Python-Zero_Dependency-3776AB?style=flat-square&logo=python&logoColor=white&labelColor=081224" alt="Python" />
  <img src="https://img.shields.io/badge/Wazuh-SIEM_%2F_HIDS-00E5FF?style=flat-square&labelColor=081224" alt="Wazuh" />
  <img src="https://img.shields.io/badge/Suricata-NIDS-F59E0B?style=flat-square&labelColor=081224" alt="Suricata" />
  <img src="https://img.shields.io/badge/nftables-Active_Response-10B981?style=flat-square&labelColor=081224" alt="nftables" />
  <img src="https://img.shields.io/badge/Integrity-SHA--256-8B5CF6?style=flat-square&labelColor=081224" alt="SHA-256" />
  <img src="https://img.shields.io/badge/Storage-SQLite-3B82F6?style=flat-square&logo=sqlite&logoColor=white&labelColor=081224" alt="SQLite" />
</p>

<div align="center">
  <a href="https://github.com/socvora/mini-soc-platform">
    <img src="https://github-readme-stats.vercel.app/api/pin/?username=socvora&repo=mini-soc-platform&bg_color=081224&border_color=1b3a5c&title_color=00e5ff&text_color=cbd5e1&icon_color=10b981&hide_border=false" alt="mini-soc-platform repo card" />
  </a>
</div>

<br />

<div align="center">
  <img src="svg/divider.svg" width="100%" alt="divider" />
</div>

<br />

## `04 //` Technical Capability Matrix

<div align="center">
  <img src="svg/skills-matrix.svg" width="100%" alt="SOCVORA Capability Matrix" />
</div>

<br />

<div align="center">
  <img src="https://img.shields.io/badge/Wazuh-081224?style=flat-square&logo=linux&logoColor=00E5FF" alt="Wazuh" />
  <img src="https://img.shields.io/badge/Suricata-081224?style=flat-square&logo=wireshark&logoColor=F59E0B" alt="Suricata" />
  <img src="https://img.shields.io/badge/Wireshark-081224?style=flat-square&logo=wireshark&logoColor=1679A7" alt="Wireshark" />
  <img src="https://img.shields.io/badge/Burp_Suite-081224?style=flat-square&logo=burpsuite&logoColor=FF6633" alt="Burp Suite" />
  <img src="https://img.shields.io/badge/Kali_Linux-081224?style=flat-square&logo=kalilinux&logoColor=557C94" alt="Kali Linux" />
  <img src="https://img.shields.io/badge/Linux_CLI-081224?style=flat-square&logo=linux&logoColor=FCC624" alt="Linux CLI" />
  <img src="https://img.shields.io/badge/Nmap-081224?style=flat-square&logo=gnubash&logoColor=10B981" alt="Nmap" />
  <img src="https://img.shields.io/badge/Python-081224?style=flat-square&logo=python&logoColor=3776AB" alt="Python" />
  <img src="https://img.shields.io/badge/JavaScript-081224?style=flat-square&logo=javascript&logoColor=F7DF1E" alt="JavaScript" />
  <img src="https://img.shields.io/badge/Docker-081224?style=flat-square&logo=docker&logoColor=2496ED" alt="Docker" />
  <img src="https://img.shields.io/badge/Git-081224?style=flat-square&logo=git&logoColor=F05032" alt="Git" />
</div>

<br />

<div align="center">
  <img src="svg/divider.svg" width="100%" alt="divider" />
</div>

<br />

## `05 //` CTF Combat Record & Achievements

<div align="center">
  <img src="svg/ctf-scoreboard.svg" width="100%" alt="SOCVORA CTF Combat Record" />
</div>

<br />

<details>
  <summary><b>📜 View All 9 Verified Security Certifications & Training Credentials</b></summary>
  <br />

| # | Credential / Competition | Issuer | Result / Role | Date | Verify |
|---:|---|---|---|---|---|
| 1 | **ESYA 2026 — Certificate of Achievement** | ESYA 2026 Technical Council | 1st No AI Bracket · 49th Overall (Team NullSector) | 2026-11-18 | — |
| 2 | **Pointer Overflow CTF 2026 — Participant & Solver** | UWSP Cybersecurity Division | 2nd Academic Division (Team NullSector) | 2026-11-10 | [Verify](https://pointeroverflowctf.com/verify/POCTF-2026-00351) |
| 3 | **Human vs Machine 01 — Division Podium** | OpenPandora | 3rd Pure Machine · 4th Overall · 30,900 pts (VKU.Null4ce) | 2026-12-08 | [Verify](https://tools.openpandora.tech/certificates.html) |
| 4 | **Raijin CTF 2026 — Participation** | Raijin CTF Team | 13th Overall · 64 Solves · 11,650 pts (Team NullSector) | 2026-12-07 | — |
| 5 | **TUCTF26 — Completion** | TUCTF | 27th University · 42nd Overall (Team Null4ce) | 2026-12-06 | — |
| 6 | **NOV4CTF 2026 — Official Jeopardy CTF** | NovaRun Organizing Committee | 18th Place (Team Null4ce) | 2026-11-29 | — |
| 7 | **BCS CTF 2026 — Participation** | Bangladesh Computer Society | 49th Global Team (48h International) | 2026-09-27 | [CTFtime](https://ctftime.org/event/3374) |
| 8 | **SOC Operations & SIEM Incident Missions** | RedSteel Training Team | Network & Cyber Security Simulator (Completed) | 2026-11-04 | — |
| 9 | **Network Missions — Certificate of Completion** | RedSteel Training Team | Network & Cyber Security Simulator (Completed) | 2026-11-04 | — |

</details>

<details>
  <summary><b>🪪 View Full-Resolution Operative Dossier Poster</b></summary>
  <br />
  <div align="center">
    <img src="assets/socvora-dossier.jpg" width="520" alt="SOCVORA Full Operative Dossier Poster" />
  </div>
</details>

<br />

<div align="center">
  <img src="svg/divider.svg" width="100%" alt="divider" />
</div>

<br />

## `06 //` GitHub Telemetry

<div align="center">
  <img height="175" src="https://github-readme-stats.vercel.app/api?username=socvora&show_icons=true&include_all_commits=true&count_private=true&bg_color=081224&border_color=1b3a5c&title_color=00e5ff&icon_color=10b981&text_color=e2e8f0&ring_color=00e5ff&hide_border=false" alt="SOCVORA GitHub Stats" />
  &nbsp;
  <img height="175" src="https://github-readme-stats.vercel.app/api/top-langs/?username=socvora&layout=compact&langs_count=6&bg_color=081224&border_color=1b3a5c&title_color=00e5ff&text_color=e2e8f0&hide_border=false" alt="SOCVORA Top Languages" />
</div>

<br />

<div align="center">
  <img src="https://streak-stats.demolab.com/?user=socvora&background=081224&border=1b3a5c&stroke=1b3a5c&ring=00e5ff&fire=f43f5e&currStreakNum=ffffff&sideNums=e2e8f0&currStreakLabel=00e5ff&sideLabels=94a3b8&dates=64748b" alt="SOCVORA Contribution Streak" />
</div>

<br />

<div align="center">
  <img src="svg/divider.svg" width="100%" alt="divider" />
</div>

<br />

## `07 //` Connect & Channels

<div align="center">
  <a href="https://nullserse.pages.dev/member/socvora"><img src="https://img.shields.io/badge/NULLSERSE-Profile-00E5FF?style=flat-square&logo=shield&logoColor=040811&labelColor=081224" alt="NULLSERSE" /></a>
  <a href="https://github.com/socvora"><img src="https://img.shields.io/badge/GitHub-socvora-F1F5F9?style=flat-square&logo=github&logoColor=white&labelColor=081224" alt="GitHub" /></a>
  <a href="https://www.linkedin.com/in/socvora-undefined-088952442"><img src="https://img.shields.io/badge/LinkedIn-socvora-0A66C2?style=flat-square&logo=linkedin&logoColor=white&labelColor=081224" alt="LinkedIn" /></a>
  <a href="https://t.me/SOCVORA"><img src="https://img.shields.io/badge/Telegram-@SOCVORA-26A5E4?style=flat-square&logo=telegram&logoColor=white&labelColor=081224" alt="Telegram" /></a>
  <a href="https://discord.com/users/1533051561712947252"><img src="https://img.shields.io/badge/Discord-Profile-5865F2?style=flat-square&logo=discord&logoColor=white&labelColor=081224" alt="Discord" /></a>
  <a href="https://www.facebook.com/share/1A95o9VVtQ/"><img src="https://img.shields.io/badge/Facebook-Profile-1877F2?style=flat-square&logo=facebook&logoColor=white&labelColor=081224" alt="Facebook" /></a>
  <a href="https://www.instagram.com/socvora"><img src="https://img.shields.io/badge/Instagram-@socvora-E4405F?style=flat-square&logo=instagram&logoColor=white&labelColor=081224" alt="Instagram" /></a>
  <a href="https://www.tiktok.com/@socvora0"><img src="https://img.shields.io/badge/TikTok-@socvora0-00F2EA?style=flat-square&logo=tiktok&logoColor=white&labelColor=081224" alt="TikTok" /></a>
  <a href="mailto:socvora@gmail.com"><img src="https://img.shields.io/badge/Email-socvora@gmail.com-F43F5E?style=flat-square&logo=gmail&logoColor=white&labelColor=081224" alt="Email" /></a>
</div>

<br />

<div align="center">
  <img src="svg/quote-footer.svg" width="100%" alt="SOCVORA Quote Footer" />
</div>
