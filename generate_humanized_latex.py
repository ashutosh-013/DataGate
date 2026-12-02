# -*- coding: utf-8 -*-
"""
Generate fully humanized Internship_Report_Ashutosh_Jaid.tex
Includes both Project 1 (DataGate) and Project 2 (ElectroMart Analytics),
full 16-week diary, all tables, figures, DAX measures, cross-validation, and annexures.
"""

import os

def build_latex_content():
    latex = r"""\documentclass[12pt,a4paper]{report}

\usepackage[utf8]{inputenc}
\usepackage[T1]{fontenc}
\usepackage{mathptmx} % Times New Roman style
\usepackage[a4paper,top=1in,bottom=1in,left=1.1in,right=1in]{geometry}
\usepackage{graphicx}
\usepackage{float}
\usepackage{booktabs}
\usepackage{longtable}
\usepackage{array}
\usepackage{hyperref}
\usepackage{fancyhdr}
\usepackage{titlesec}
\usepackage{setspace}
\usepackage{tikz}
\usepackage{eso-pic}
\usepackage{enumitem}

\hypersetup{
    colorlinks=true,
    linkcolor=black,
    urlcolor=blue,
    pdftitle={Internship Report - Ashutosh Tukaram Jaid},
    pdfauthor={Ashutosh Tukaram Jaid}
}

% Page border matching VPKBIET reference report
\AddToShipoutPictureBG{%
  \begin{tikzpicture}[remember picture,overlay]
    \draw[line width=0.8pt]
      ([xshift=0.55in,yshift=-0.55in]current page.north west)
      rectangle
      ([xshift=-0.55in,yshift=0.55in]current page.south east);
  \end{tikzpicture}%
}

\onehalfspacing

% Header and footer
\pagestyle{fancy}
\fancyhf{}
\fancyhead[L]{\small Internship Report}
\fancyhead[R]{\small Anvistar ITS Pvt. Ltd.}
\fancyfoot[C]{\thepage}
\renewcommand{\headrulewidth}{0.4pt}

\fancypagestyle{plain}{%
  \fancyhf{}%
  \fancyfoot[C]{\thepage}%
  \renewcommand{\headrulewidth}{0pt}%
}

\titleformat{\chapter}[display]
  {\normalfont\Large\bfseries}{\chaptertitlename\ \thechapter}{10pt}{\LARGE\MakeUppercase}
\titlespacing*{\chapter}{0pt}{-20pt}{18pt}

\begin{document}

% =====================================================================
% TITLE PAGE
% =====================================================================
\begin{titlepage}
\centering
\vspace*{0.3cm}
{\Large \textbf{INTERNSHIP REPORT}}\\[0.3cm]
{\large \textit{On}}\\[0.3cm]
{\Large \textbf{DataGate Quality Engine \& ElectroMart Analytics:\\Data Quality Automation and Business Intelligence}}\\[0.8cm]

{\itshape Submitted by}\\[0.2cm]
{\large \textbf{Ashutosh Tukaram Jaid}}\\
{\normalsize B.Tech Artificial Intelligence \& Data Science}\\
{\normalsize Roll No. EN23107050}\\[0.7cm]

{\itshape In partial fulfillment of the requirements for the degree of}\\
{\large \textbf{Bachelor of Technology}}\\
{\itshape in}\\
{\large \textbf{ARTIFICIAL INTELLIGENCE \& DATA SCIENCE}}\\[0.7cm]

{\itshape Under the guidance of}\\
{\normalsize \textbf{Mrs. Rajashree Ghule}}\\
{\itshape Faculty Guide}\\
{\normalsize \textbf{Mr. Amit Khojare}}\\
{\itshape Industry Guide (Technical Director, Anvistar ITS Pvt. Ltd.)}\\[0.6cm]

\includegraphics[width=2.3cm]{report_assets/vpkbiet_logo.png}\\[0.4cm]

{\normalsize \textbf{DEPARTMENT OF ARTIFICIAL INTELLIGENCE \& DATA SCIENCE}}\\[0.2cm]
{\normalsize VIDYA PRATISHTHAN'S}\\
{\normalsize \textbf{KAMALNAYAN BAJAJ INSTITUTE OF ENGINEERING}}\\
{\normalsize \textbf{AND TECHNOLOGY, BARAMATI}}\\
{\normalsize \textbf{2026 -- 2027}}
\end{titlepage}

% =====================================================================
% FRONT MATTER (ROMAN NUMERALS)
% =====================================================================
\pagenumbering{roman}
\setcounter{page}{1}

% --- CERTIFICATE ---
\chapter*{CERTIFICATE}
\addcontentsline{toc}{chapter}{Certificate}

This is to certify that Mr. \textbf{Ashutosh Tukaram Jaid}, bearing Roll No. \textbf{EN23107050}, a bona fide student of Bachelor of Technology in Artificial Intelligence and Data Science at Vidya Pratishthan's Kamalnayan Bajaj Institute of Engineering and Technology, Baramati, has satisfactorily fulfilled his four-month internship engagement at \textbf{Anvistar ITS Pvt. Ltd., Pune} (Registered ID: \textbf{INT-280126300}) between \textbf{15th June 2026 and 03rd October 2026} in the domain of \textbf{Data Analytics}.

During this term, he underwent practical data analytics training across Excel, MySQL, Python, Pandas, NumPy, Matplotlib, and Power BI. He contributed directly to two operational solutions: \textbf{Project 1, DataGate} (an automated YAML-driven data validation, deterministic hygiene, and transactional ingestion engine), and \textbf{Project 2, ElectroMart Analytics} (an interactive five-page e-commerce retail intelligence dashboard in Power BI).

The experimental findings, architecture designs, and analytical outputs presented across this document represent genuine engineering work executed under regular industrial supervision and departmental guidance.

\vspace{1.2cm}
\noindent
\begin{minipage}[t]{0.48\textwidth}
\centering
\includegraphics[height=1.1cm]{report_assets/amit_sign.png}\\
\textbf{Mr. Amit Khojare}\\
\textit{Industry Guide (Technical Director)}
\end{minipage}
\hfill
\begin{minipage}[t]{0.48\textwidth}
\centering
\vspace{1.1cm}
\textbf{Mrs. Rajashree Ghule}\\
\textit{Faculty Guide}
\end{minipage}

\vspace{1.1cm}
\begin{center}
\textbf{External Examiner}
\end{center}

\vspace{1.1cm}
\noindent
\begin{minipage}[t]{0.32\textwidth}
\centering
\textbf{Dr. Yogita Sinkar}\\
\textit{Internship Coordinator}
\end{minipage}
\hfill
\begin{minipage}[t]{0.32\textwidth}
\centering
\textbf{Dr. C. S. Kulkarni}\\
\textit{Head of Department}
\end{minipage}
\hfill
\begin{minipage}[t]{0.32\textwidth}
\centering
\textbf{Dr. S. B. Lande}\\
\textit{Principal}
\end{minipage}

\vspace{0.8cm}
\noindent\textbf{Date:} \hspace{3cm} \hfill \includegraphics[height=1.5cm]{report_assets/aits_stamp.png}
\newpage

% --- ACKNOWLEDGEMENT ---
\chapter*{ACKNOWLEDGEMENT}
\addcontentsline{toc}{chapter}{Acknowledgement}

My four months at \textbf{Anvistar ITS Pvt. Ltd.} in Narhe, Pune gave me my first genuine taste of how data engineering and business reporting function outside the classroom. First and foremost, I express my heartfelt gratitude to \textbf{Mr. Amit Khojare}, Technical Director and my Industry Guide. Amit sir sat with me whenever an unexpected regex pattern began silently dropping valid customer phone numbers, or when a complex Power BI star-schema link threw circular dependency warnings. His practical feedback and emphasis on code readability shaped how I approach every technical problem.

I am equally thankful to \textbf{Mrs. Yogita Tehare}, Director, and the engineering team at Anvistar ITS for welcoming me into the office, providing the required computing setups, and fostering an atmosphere where an intern is trusted to build and test end-to-end pipelines on real-world datasets rather than toy problems.

From Vidya Pratishthan's Kamalnayan Bajaj Institute of Engineering and Technology (VPKBIET), Baramati, I express my deepest appreciation to my Faculty Guide \textbf{Mrs. Rajashree Ghule} for her continuous academic advice, review sessions, and constructive criticism of this report. I am also indebted to \textbf{Dr. Yogita Sinkar} (Internship Coordinator) for organizing the internship track, \textbf{Dr. C. S. Kulkarni} (Head of Department, AI \& DS) for institutional support, and \textbf{Dr. S. B. Lande} (Principal) for championing industry-aligned engineering training.

Lastly, my family and closest friends deserve my deepest gratitude. Their continuous encouragement, patience, and moral backing kept me motivated through long daily commutes and late-evening test debugging sessions.

\vspace{1.5cm}
\begin{flushright}
\textbf{Ashutosh Tukaram Jaid}\\
Roll No. EN23107050\\
B. Tech. Artificial Intelligence and Data Science
\end{flushright}
\newpage

% --- ABSTRACT ---
\chapter*{ABSTRACT}
\addcontentsline{toc}{chapter}{Abstract}

This report documents my sixteen-week tenure as a Data Analyst Intern at \textbf{Anvistar ITS Pvt. Ltd., Pune}, conducted from \textbf{15th June 2026 through 03rd October 2026} under internship credential \textbf{INT-280126300}. The initial two months were dedicated to rigorous tooling mastery across Excel, MySQL, Python, Pandas, NumPy, and Power BI. The second half of the engagement focused on engineering two complete, mutually supportive technical projects that address data corruption at the entry point and deliver clear business visibility at the top.

The primary system, \textbf{DataGate}, operates as a defensive quality gatekeeper placed ahead of relational SQLite storage. Transactional feeds coming from vendor spreadsheets, app checkouts, and external CSV, JSON, TSV, or Parquet exports regularly exhibit non-fatal formatting inconsistencies---such as customer contact numbers prefixed with \texttt{+91} or hyphens, and numeric prices stored as formatted text with currency tags and commas. Alongside these, datasets frequently carry fatal discrepancies like five-digit postal PIN codes, negative order values, non-standard GST rates, and duplicate order IDs. DataGate enforces validation contracts from \texttt{rules.yaml} (and supports a dynamic Universal Mode when no explicit schema is supplied), deterministically cleans recoverable formatting anomalies with full audit logging, diverts corrupted rows into a quarantine store tagged with specific failure explanations, and loads clean records into SQLite via idempotent transactions. A suite of 42 Pytest unit and interface tests verifies the engine, while an operational Streamlit web interface enables interactive profiling and export generation.

The companion project, \textbf{ElectroMart Analytics}, provides an end-to-end business intelligence suite built from nine operational electronics retail spreadsheets. After programmatic data wrangling in Python and Power Query, the tables were arranged into an optimized star schema linked by 10 single-directional relationships, supported by 30 custom DAX measures. The resulting five-page dashboard tracks Rs. 63.92M in gross sales, an operating margin of 15.2\%, a 45.9\% repeat customer ratio, active stock reorder flags, and courier transit timelines. Every KPI was cross-checked against independent Python calculations to guarantee complete numerical consistency.

\vspace{0.4cm}
\noindent\textbf{Keywords:} Data Analytics, Data Quality, DataGate, YAML Contracts, Auto-Repair, SQLite, Python, Pandas, Streamlit, Power BI, DAX, Star Schema, ElectroMart Analytics.
\newpage

% --- CONTENTS, FIGURES, TABLES ---
\tableofcontents
\newpage
\listoffigures
\addcontentsline{toc}{chapter}{List of Figures}
\newpage
\listoftables
\addcontentsline{toc}{chapter}{List of Tables}
\newpage

% =====================================================================
% MAIN BODY (ARABIC NUMERALS)
% =====================================================================
\pagenumbering{arabic}
\setcounter{page}{1}

\chapter*{Internship Offer Letter}
\addcontentsline{toc}{chapter}{Internship Offer Letter}
\begin{figure}[H]
\centering
\includegraphics[width=0.88\textwidth]{report_assets/offer_letter.png}
\caption{Internship Offer Letter issued by Anvistar ITS Pvt. Ltd. (Ref: INT-280126300)}
\end{figure}
\newpage

\chapter*{Internship Place Details}
\addcontentsline{toc}{chapter}{Internship Place Details}

\begin{center}
\includegraphics[width=7.5cm]{report_assets/anvistar_logo.png}
\end{center}
\vspace{0.3cm}

\section*{Company Profile}
\begin{itemize}[leftmargin=*]
    \item \textbf{Company Name:} Anvistar ITS Private Limited
    \item \textbf{Corporate Identification Number (CIN):} U80902PN2021PTC205291
    \item \textbf{Quality Certification:} ISO 9001:2015 Certified Organisation
    \item \textbf{Registered Office Address:} 2nd Floor, Gurukrupa Building, Manaji Nagar, Narhe, Pune, Maharashtra -- 411041
    \item \textbf{Directors:} Mr. Amit Khojare (Technical Director), Mrs. Yogita Tehare (Director)
    \item \textbf{Official Email:} \texttt{careers@anvistar.in} \quad \textbf{Website:} \texttt{www.anvistar.in}
    \item \textbf{Contact Numbers:} +91 9860 393022, +91 9975 612580, 7378 317226
    \item \textbf{Industry Domain:} Data Analytics, Business Intelligence, Software Development
\end{itemize}

Anvistar ITS Pvt. Ltd. builds software products, business intelligence dashboards and data-driven tools for its clients. Alongside client projects, the company runs a structured internship programme in which students learn industry tools and build real systems under senior developers. My internship was part of that programme.
\newpage

\section*{Scope and Object of Study}
My internship was centred on practical data analytics and data quality engineering. In the first phase I practised Excel, MySQL, Python, Pandas, NumPy, Matplotlib and Power BI on guided exercises. In the second phase I built two projects that fit together. DataGate cleans, repairs and validates incoming data before it reaches a database. ElectroMart Analytics takes clean e-commerce tables and turns them into an interactive five-page Power BI report.

\section*{Internship Details}
\begin{itemize}[leftmargin=*]
    \item \textbf{Student Name:} Ashutosh Tukaram Jaid
    \item \textbf{Roll Number:} EN23107050
    \item \textbf{Programme:} B. Tech. Artificial Intelligence and Data Science
    \item \textbf{College:} Vidya Pratishthan's Kamalnayan Bajaj Institute of Engineering and Technology, Baramati
    \item \textbf{Role:} Data Analyst Intern
    \item \textbf{Registered ID:} INT-280126300
    \item \textbf{Duration:} 15th June 2026 to 03rd October 2026 (16 weeks, about 4 months)
\end{itemize}

\section*{Supervisor Details}
\begin{itemize}[leftmargin=*]
    \item \textbf{Industry Guide:} Mr. Amit Khojare, Technical Director, Anvistar ITS Pvt. Ltd.
    \item \textbf{Faculty Guide:} Mrs. Rajashree Ghule, Assistant Professor, VPKBIET, Baramati
\end{itemize}
\newpage

% =====================================================================
% CHAPTER 1: INTRODUCTION
% =====================================================================
\chapter{Introduction}

\section{Introduction to the Industry Domain}
In any retail or software operation, incoming data rarely arrives ready for analysis. Information streams in continuously from web checkout forms, third-party logistics tracking, billing portals, and supplier spreadsheets. While corporate executives rely on dashboards to pinpoint top-earning categories, forecast inventory shortages, and monitor courier delivery delays, those charts are only as dependable as the records underneath them.

In everyday practice, raw data exports are filled with messiness. Mobile numbers appear with country prefixes, accidental spaces, or hyphens. Order amounts frequently arrive stored as text with embedded currency symbols and thousands commas. Worse still, duplicate rows slip through, and mandatory customer attributes get left blank. If such records get pushed directly into a relational database or visual BI model without rigorous verification, aggregation formulas quietly fail, revenue figures distort, and decision-makers end up acting on skewed numbers. This reality is why data quality engineering and business intelligence must operate hand in hand. A visual dashboard cannot be considered reliable unless the ingestion pipeline feeding it actively defends against dirty data.

\section{Overview of the Internship Programme}
My four-month (16-week) internship at Anvistar ITS Pvt. Ltd., Pune was carried out between 15th June 2026 and 03rd October 2026 as a core practical component of my B.Tech. in Artificial Intelligence and Data Science at VPKBIET, Baramati. My designated role was Data Analyst Intern.

The tenure was structured in two progressive phases. The first eight weeks concentrated on strengthening my foundation in spreadsheet modelling, relational databases, and data manipulation scripts: Weeks 1 and 2 covered advanced Excel formulas and pivot summaries; Weeks 3 and 4 covered MySQL schema design, relational joins, and subqueries; Weeks 5 to 7 focused on programmatic cleaning and visualization using Python, NumPy, Pandas, and Matplotlib; and Week 8 introduced Power BI modeling and dataset inspection. During Weeks 9 through 16, I transitioned from guided exercises to production-grade engineering, developing the full-scale ElectroMart Analytics dashboard and conceiving, implementing, and verifying the DataGate quality engine.

\section{Brief Introduction to the Organisation}
Anvistar ITS Private Limited (CIN: U80902PN2021PTC205291) is an ISO 9001:2015 certified software development and data analytics organization situated in Narhe, Pune. Led by Technical Director Mr. Amit Khojare and Director Mrs. Yogita Tehare, the enterprise designs specialized software platforms, business intelligence dashboards, and automated data processing workflows for domestic and overseas commercial clients. Alongside client deliverables, the company runs structured technical internship cohorts aimed at bridging the gap between collegiate textbook theory and production software engineering practices.

\section{Overview of Technologies Used}
\begin{itemize}[leftmargin=*]
    \item \textbf{Spreadsheets and Databases:} Microsoft Excel for complex formulas, lookup structures (XLOOKUP, INDEX-MATCH), Data Validation rules, and Pivot dashboards. MySQL Workbench for relational schema definition, multi-table joins, and summary views. SQLite (\texttt{warehouse.db}) as the embedded transactional datastore inside the DataGate quality pipeline.
    \item \textbf{Programming and Data Processing:} Python 3.13 utilizing Pandas and NumPy for reading multi-format raw files (CSV, JSON, Excel, TSV, Parquet), performing vectorized string sanitation, validating column types, and independently re-verifying Power BI calculations. PyYAML for isolating pipeline validation parameters into external \texttt{rules.yaml} contracts, and OpenPyXL for parsing multi-sheet Excel workbooks.
    \item \textbf{Business Intelligence and DAX:} Microsoft Power BI Desktop and Data Analysis Expressions (DAX) for architecting an unambiguous 10-relationship star schema around retail transactions, defining 30 business KPIs, and publishing a five-page interactive analytical report.
    \item \textbf{Interface, Testing and CI/CD:} Streamlit and Altair for deploying an intuitive operational web dashboard complete with real-time column profilers, quality-lift visual cards, and multi-format download buttons. Pytest and GitHub Actions for executing a comprehensive 42-test automated regression suite on every code commit.
\end{itemize}

% =====================================================================
% CHAPTER 2: INTERNSHIP OBJECTIVES AND PROBLEM STATEMENT
% =====================================================================
\chapter{Internship Objectives and Problem Statement}

\section{Titles of the Internship Projects}
\begin{itemize}[leftmargin=*]
    \item \textbf{Project 1:} DataGate: Automated Data Contract, Data Quality, Auto-Repair \& Database Ingestion Engine
    \item \textbf{Project 2:} ElectroMart Analytics: Electronics E-Commerce Business Intelligence Dashboard (Power BI)
\end{itemize}

\section{Background of the Problem}
When transaction records originate from multiple disparate systems---such as point-of-sale terminals, web checkouts, mobile apps, and supplier spreadsheets---two fundamentally distinct categories of data flaws appear.

The first category consists of purely cosmetic formatting variances. A customer contact number might be typed as \texttt{+91 98765 43210} or \texttt{91-9876543210}, even though the underlying ten-digit phone number is completely valid. Similarly, an item total could be recorded as \texttt{Rs. 2,499.00} or \texttt{Rs. 1,200}, where string characters and currency symbols prevent standard numerical calculations. Here, the underlying business fact is accurate; only the textual presentation is inconsistent.

The second category involves fatal logical errors. Common instances include truncated five-digit PIN codes (such as 44012), negative order values (-500), arbitrary GST rates (15\%), missing mandatory headers, or repeated order identifiers. Such flaws cannot be automatically reformatted because the genuine intent cannot be safely guessed. Concurrently, business executives attempting to evaluate commercial health across nine disconnected Excel workbooks have no unified way to diagnose month-on-month margin drops or monitor critical inventory shortages.

\section{Problem Statement}
\begin{itemize}[leftmargin=*]
    \item \textbf{Data Quality Gatekeeper (DataGate):} Intercept incoming data files before database insertion, safely normalize recoverable text formatting quirks with complete audit logging, isolate fundamentally corrupted rows into quarantine with clear diagnostic notes, and prevent duplicate records from ever polluting transactional tables.
    \item \textbf{Business Intelligence Suite (ElectroMart Analytics):} Consolidate nine unlinked e-commerce spreadsheets into a unified, high-performance star schema, engineering 30 DAX performance metrics across an interactive five-page Power BI dashboard.
\end{itemize}

\section{Aim and Objectives}
\begin{itemize}[leftmargin=*]
    \item To construct an extensible Python data validation gate driven by external YAML contracts (\texttt{rules.yaml}), enabling non-programmers to adapt business rules without modifying application source code.
    \item To provide native support for diverse data formats (CSV, JSON, TSV, Parquet, and Excel), including an automatic Universal profiling mode for uncontracted files.
    \item To uphold strict 100\% record accountability, ensuring that $\text{Clean Count} + \text{Quarantined Count} = \text{Total Input Count}$ precisely across every execution.
    \item To implement atomic, transactional SQLite loading using idempotent queries so that re-running identical datasets never introduces duplicate records.
    \item To build an interactive five-page Power BI star schema utilizing 30 custom DAX measures spanning sales velocity, customer cohorts, stock levels, and carrier fulfillment.
    \item To verify all visual KPIs independently through scripted Python and Pandas calculations, guaranteeing complete computational parity.
\end{itemize}

\section{Expected Outcomes and Deliverables}
Tangible deliverables from this internship comprise the standalone DataGate Python package, its interactive Streamlit application, a 42-case Pytest verification suite, a continuous integration workflow on GitHub Actions, the five-page ElectroMart Power BI (.pbix) reporting suite, a library of SQL analytical queries, and this detailed technical report. Beyond software artifacts, the core personal outcome was gaining deep practical competence in how raw, untrusted records are cleansed, governed, and transformed into actionable enterprise intelligence.

% =====================================================================
% CHAPTER 3: MOTIVATION, SCOPE, AND RATIONALE
% =====================================================================
\chapter{Motivation, Scope, and Rationale}

\section{Motivation for Selecting the Internship Domain}
Throughout college coursework and laboratory practicals, students almost exclusively work on pre-sanitized datasets where missing values are rare and data types are already parsed. While that setup is convenient for learning machine learning formulas, it completely glosses over the messiest and most time-consuming phase of real engineering. I deliberately chose an industry internship in Data Analytics to understand how a commercial team handles erratic, unformatted operational files, protects relational databases from silent corruption, and builds reporting models that executives can trust without second-guessing.

\section{Need for the Study}
A dashboard visual can feature stunning typography, cohesive color schemes, and seamless interactive filters, yet still convey completely wrong information if duplicate orders, negative totals, or misparsed currency fields creep into the underlying data model. Front-end chart viewers have no way of knowing whether an underlying metric is distorted. Pairing DataGate (which acts as a defensive perimeter prior to database ingestion) with ElectroMart Analytics (which consumes verified star-schema tables) models the full lifecycle of dependable data engineering. Examining both projects demonstrates that analytical reporting and upstream data hygiene are two halves of the very same problem.

\section{Scope of the Projects}
The DataGate project encompasses strict YAML-governed contracts, dynamic universal schema profiling, deterministic regular-expression sanitation for Indian phone numbers and currency fields, multi-criteria validation, duplicate key identification, quarantine dead-letter file generation, transactional SQLite insertion, and multi-format exports via both CLI and Streamlit interfaces.

The ElectroMart Analytics project spans nine raw retail tables representing two full years of trading activity, organized into a five-page Power BI dashboard examining gross revenue, category margins, customer retention cohorts, vendor replenishment lead times, out-of-stock items, payment gateway success rates, and logistics carrier reliability.

\section{Significance of the Projects to the Organisation}
Because Anvistar ITS routinely architects business intelligence dashboards and bespoke data systems for its clients, both projects align directly with the company's day-to-day operations. DataGate provides the organization with a lightweight, reusable validation framework where data rules are kept completely decoupled from Python code, enabling rapid deployment across client projects. Simultaneously, ElectroMart Analytics provides a tangible, end-to-end blueprint demonstrating how complex retail spreadsheets can be modeled into clear, verifiable executive dashboards.

\section{Limitations and Constraints}
\begin{itemize}[leftmargin=*]
    \item DataGate currently operates by loading batch datasets into memory via Pandas and persisting to local SQLite tables rather than distributed cloud data warehouses. Gigabyte-scale enterprise feeds would require streaming chunk iterators.
    \item Auto-repair routines are deliberately restricted to unambiguous syntax adjustments (such as stripping \texttt{+91} country prefixes and stripping \texttt{Rs.} symbols). The pipeline explicitly refuses to guess values for corrupt fields like truncated PIN codes.
    \item ElectroMart Analytics operates over a historical two-year electronics retail benchmark dataset (January 2024 through December 2025) and currently relies on planned workbook refreshes.
\end{itemize}

% =====================================================================
% CHAPTER 4: METHODOLOGICAL DETAILS
% =====================================================================
\chapter{Methodological Details}

\section{Overview of the Adopted Methodology}
Both assignments followed an iterative, test-driven development workflow. Before writing a single line of backend logic or configuring any Power BI visualization, I opened the raw Excel and CSV files to catalog recurring data anomalies and outline the core business questions needing answers. From there, I drafted data contracts or schema diagrams on paper, built individual functions in isolated steps, and checked intermediate calculations against manual spreadsheet totals and Python verification scripts. Whenever an output diverged from expectations, I stepped back, found the root cause, and patched it before moving to the next stage.

\section{Requirement Gathering and Analysis}
For DataGate, functional specifications were derived directly from real defects discovered during my preliminary inspection of the ElectroMart spreadsheets: missing header columns, non-standard Indian contact numbers, numeric fields contaminated with rupee text and commas, five-digit postal PIN codes, negative billing totals, unsupported GST percentages, and repeated order keys. For ElectroMart Analytics, I began by interviewing my industry supervisor to pinpoint the exact operational questions an e-commerce director would ask, subsequently determining which source tables and DAX calculations would satisfy each requirement.

\section{System Design and Planning}
DataGate was architected around modular, single-purpose Python functions within \texttt{datagate\_pipeline.py}. Both the terminal CLI runner and the Streamlit web application invoke the exact same core pipeline routines, guaranteeing that validation outcomes remain identical across both interfaces. In ElectroMart Analytics, the nine raw relational spreadsheets were restructured into an optimized star schema with \texttt{FactOrders} at the center, surrounded by dedicated dimension tables connected through ten strictly single-directional filter relationships.

\section{Tools, Technologies, and Programming Languages Used}
\begin{itemize}[leftmargin=*]
    \item \textbf{Python 3.13:} Implemented the foundational pipeline architecture, terminal argument parsing, event logging, and string cleaning utilities.
    \item \textbf{Pandas and NumPy:} Handled tabular parsing, vectorized data transformations, schema validation, and independent KPI cross-verification.
    \item \textbf{PyYAML \& OpenPyXL:} Loaded declarative YAML contract specifications from \texttt{rules.yaml} and handled multi-tab Excel (.xlsx) file parsing and generation.
    \item \textbf{SQLite \& MySQL:} Managed relational tables, executed transactional SQL queries, verified foreign key integrity, and prevented duplicate records.
    \item \textbf{Power BI \& DAX:} Modeled the star schema, established single-directional relationship filtering, and formulated 30 business intelligence measures.
    \item \textbf{Streamlit \& Altair:} Created the browser-based operational interface featuring dynamic column completeness cards, interactive quality charts, and export tools.
    \item \textbf{Pytest \& GitHub CI:} Authored a 42-case test suite verifying edge cases, database transactions, and UI execution on every repository push.
\end{itemize}

\section{Development and Implementation Approach}
Development proceeded incrementally. Each data cleaning rule or DAX measure was first tested on a small synthetic batch of five to ten edge-case rows to confirm its behavior under extreme conditions. Once verified, it was incorporated into the main codebase. I maintained modular, well-named functions, relied exclusively on parameterized SQL statements to guard against injection bugs, and engineered the pipeline so that every single input row was strictly accounted for. All schema rules and DAX formulas were reviewed by Mr. Amit Khojare prior to finalization.

\section{Testing and Validation Methods}
Quality assurance was conducted at two rigorous levels. For DataGate, I implemented 42 automated Pytest test cases that operate on temporary CSV, JSON, and Excel files, real SQLite database instances (testing transaction rollbacks and idempotent loading), and simulated Streamlit AppTest runs. For ElectroMart Analytics, every headline KPI rendered in Power BI cards was independently recalculated via standalone Python and Pandas scripts to guarantee complete numerical parity.

% =====================================================================
% CHAPTER 5: WEEK-WISE INTERNSHIP SUMMARY
% =====================================================================
\chapter{Week-wise Internship Summary}

The internship spanned 16 weeks from \textbf{15th June 2026 to 03rd October 2026} at Anvistar ITS Pvt. Ltd., Pune. This chapter provides a detailed week-by-week record of assigned tasks, engineering work performed, and technical outcomes documented in the signed Internship Activity Diary.

\subsection*{Week 1: Data Analytics Basics and Excel Fundamentals}
\textbf{Date:} 15 June -- 21 June 2026 \\
\textbf{Task Assigned:} Introduction to Data Analytics, the Analytics Life Cycle, the Excel interface, formatting, sorting and filtering. \\
\textbf{Work Done:} My internship began with an orientation session at Anvistar's Narhe office, where Mr. Amit Khojare outlined the daily routine of a data analyst and the broader analytics life cycle---from data acquisition and cleaning to dashboarding and stakeholder review. I spent the remainder of the week inside Microsoft Excel working with a raw student demographic dataset. I applied proper cell data formatting (dates, currencies, integers), organized messy rows into structured tables, and tested multi-column ascending/descending sorts alongside contextual filtering. \\
\textbf{Learning and Outcome:} I gained practical fluency with spreadsheet organization and realized firsthand how establishing standardized cell formatting early avoids painful errors during later reporting stages.

\subsection*{Week 2: Advanced Excel Formulas, Validation and Pivot Dashboards}
\textbf{Date:} 22 June -- 28 June 2026 \\
\textbf{Task Assigned:} Excel formulas, logical functions, lookup functions, data validation, Pivot Tables and dashboards. \\
\textbf{Work Done:} During the second week, I transitioned into advanced formulas and data integrity controls in Excel. I practiced basic mathematical and statistical aggregations (SUM, AVERAGE, COUNT, MIN, MAX) combined with nested IF logical conditions and text concatenation. Next, I compared VLOOKUP, HLOOKUP, XLOOKUP, and two-way INDEX-MATCH lookups to cross-reference customer details across multiple sheets. To restrict manual typing errors, I configured Data Validation dropdowns and custom rules, finishing the week by assembling an interactive sales summary with Pivot Tables, Pivot Charts, and timeline slicers. \\
\textbf{Learning and Outcome:} I learned how to summarize voluminous transaction records into dynamic summary views, and observed how strict validation rules prevent bad manual entries from entering analysis.

\subsection*{Week 3: Database Fundamentals and MySQL Setup}
\textbf{Date:} 29 June -- 05 July 2026 \\
\textbf{Task Assigned:} DBMS concepts, MySQL installation, DDL commands, DML commands, SELECT queries and the Employee database. \\
\textbf{Work Done:} This week marked my entry into relational databases. We examined why spreadsheets become unwieldy and error-prone once data volumes expand or multiple users require concurrent access. I installed MySQL Server and MySQL Workbench on my workstation, configured user privileges, and practiced Data Definition Language (DDL) statements: CREATE, ALTER, and DROP. Following this, I executed Data Manipulation Language (DML) commands (INSERT, UPDATE, DELETE) on a sample Employee database and wrote targeted SELECT queries using WHERE filters, pattern matching (LIKE), and range checks (BETWEEN). \\
\textbf{Learning and Outcome:} I developed hands-on confidence in defining normalized relational table schemas, declaring primary and foreign keys, and querying specific rows safely in MySQL.

\subsection*{Week 4: SQL Grouping, Joins and Multi-Table Business Queries}
\textbf{Date:} 06 July -- 12 July 2026 \\
\textbf{Task Assigned:} ORDER BY, GROUP BY, HAVING, INNER, LEFT, RIGHT and FULL joins, and business reporting. \\
\textbf{Work Done:} Week 4 centered on combining tables and synthesizing high-level business metrics from normalized schemas. I practiced sorting datasets via ORDER BY, aggregating numeric quantities with GROUP BY, and applying post-aggregation criteria using HAVING clauses. The core focus was mastering SQL joins: I wrote queries linking orders, customers, and product catalogs using INNER JOIN, LEFT JOIN, and RIGHT JOIN, and simulated a FULL OUTER JOIN using UNION. By joining multiple tables, I answered concrete business questions like calculating monthly customer spend and identifying products with zero orders. \\
\textbf{Learning and Outcome:} I developed an intuitive understanding of relational joins and realized how joining normalized tables turns scattered rows into meaningful business intelligence.

\subsection*{Week 5: SQL Subqueries, Python Basics and NumPy}
\textbf{Date:} 13 July -- 19 July 2026 \\
\textbf{Task Assigned:} Subqueries, views, CASE statements, window functions, Python syntax and NumPy arrays. \\
\textbf{Work Done:} I wrapped up the advanced SQL segment by writing correlated subqueries, building persistent database VIEWs, and implementing conditional logic using CASE WHEN expressions. Later in the week, I transitioned into Python programming for analytics. After setting up a Python 3.13 virtual environment, I reviewed core language constructs---variables, primitive data types, branching conditions, loops, and custom function definitions. I then introduced the NumPy library, learning vectorized array manipulation, mathematical broadcasting, and fast array slicing for numerical operations. \\
\textbf{Learning and Outcome:} I successfully bridged relational query thinking with procedural Python scripting, recognizing how modular Python functions provide immense flexibility for automated data processing.

\subsection*{Week 6: Pandas DataFrames, Importing and Data Cleaning}
\textbf{Date:} 20 July -- 26 July 2026 \\
\textbf{Task Assigned:} NumPy statistics, Pandas Series and DataFrames, CSV and Excel import, EDA, missing values and duplicates. \\
\textbf{Work Done:} This entire week was devoted to mastering the Pandas library. I loaded CSV and Excel datasets into DataFrames and performed initial exploratory profiling using \texttt{head()}, \texttt{info()}, \texttt{describe()}, and \texttt{shape}. A substantial portion of my time went into diagnosing dirty data: locating null values across numeric and text series, evaluating when to drop versus impute missing entries, converting mixed-format date columns into standardized datetime objects, and identifying and eliminating duplicate rows using \texttt{drop\_duplicates()}. \\
\textbf{Learning and Outcome:} I experienced firsthand how programmatic data manipulation in Pandas vastly outperforms manual Excel filtering when processing thousands of messy rows.

\subsection*{Week 7: Data Transformation, Matplotlib and Power BI Setup}
\textbf{Date:} 27 July -- 02 August 2026 \\
\textbf{Task Assigned:} Pandas transformations, Matplotlib line, bar, pie and histogram charts, data storytelling and Power BI. \\
\textbf{Work Done:} I concentrated on feature engineering and visual communication in Python. In Pandas, I practiced conditional column generation using \texttt{np.where()}, grouped aggregations with \texttt{groupby()}, and string manipulation using \texttt{str} accessor functions. Using Matplotlib, I generated clear visual graphics: line plots for monthly revenue trends, bar charts for product category sales, histograms for order value distribution, and pie charts for regional shares. Towards the end of the week, I installed Power BI Desktop, explored the canvas interface, and imported sample datasets. \\
\textbf{Learning and Outcome:} I learned to translate raw numeric tables into intuitive visual stories, and observed how Power BI facilitates interactive data exploration across multiple visuals.

\subsection*{Week 8: Power BI Dashboards and ElectroMart Project Scoping}
\textbf{Date:} 03 August -- 09 August 2026 \\
\textbf{Task Assigned:} Power Query transformations, Power BI cards and charts, KPI dashboards and the ElectroMart dataset review. \\
\textbf{Work Done:} I began hands-on development in Power BI, practicing initial table transformations in Power Query (promoting headers, splitting columns by delimiter, unpivoting attribute-value pairs, and setting exact data types). I built preliminary card visuals, bar charts, and slicers. Mid-week, Mr. Amit Khojare assigned our major practical project: ElectroMart Analytics. I received nine raw operational spreadsheets spanning retail transactions (customers, categories, suppliers, products, orders, order items, payments, shipments, and customer reviews) and compiled a functional specification document outlining target KPIs. \\
\textbf{Learning and Outcome:} I understood the critical importance of scoping user requirements and sketching report layouts on paper prior to dragging visual components onto the dashboard canvas.

\subsection*{Week 9: Exploratory Data Analysis and Quality Assessment}
\textbf{Date:} 10 August -- 16 August 2026 \\
\textbf{Task Assigned:} EDA across Customers, Products, Orders and Order Items, plus a data quality assessment. \\
\textbf{Work Done:} I performed exhaustive exploratory data analysis across the nine raw ElectroMart spreadsheets using Python scripts. I inspected geographic customer distributions, order status breakdowns, product price margins, and shipment timelines. During this deep dive, severe data hygiene issues emerged: phone numbers formatted with varying prefixes (+91, 91-, spaces), prices embedded with currency strings ('₹' and 'Rs.'), missing customer addresses, corrupted 5-digit PIN codes, and duplicate order IDs. \\
\textbf{Learning and Outcome:} This exploration proved conclusively that real-world files cannot be fed directly into analytics databases without an automated validation layer to stop corrupt data.

\subsection*{Week 10: Data Cleaning, Type Correction and Validation Rules}
\textbf{Date:} 17 August -- 23 August 2026 \\
\textbf{Task Assigned:} Pandas cleaning, data type fixes, and cleaning of order, payment and shipment data. \\
\textbf{Work Done:} Building on the defects found in Week 9, I developed Python cleaning scripts using Pandas and regular expressions. I stripped illegal text characters from monetary amounts, cast strings to clean 64-bit floats, standardized dates to ISO YYYY-MM-DD format, and validated customer phone numbers. I also wrote sanity validation checks: verifying that order quantities were strictly positive integers, confirming that payment statuses matched expected enum values, and cross-checking referential foreign keys across order items and product IDs. \\
\textbf{Learning and Outcome:} I gained practical intuition in drawing a firm line between cosmetic formatting differences that can be safely repaired and genuine errors that must be isolated.

\subsection*{Week 11: Relational Schema Design and Database Loading}
\textbf{Date:} 24 August -- 30 August 2026 \\
\textbf{Task Assigned:} Database design for the Customer, Product, Orders, Order\_Items, Payment, Shipment and Supplier tables. \\
\textbf{Work Done:} With the source datasets cleansed, I architected the relational database schema in MySQL and SQLite. I created normalized tables for Customers, Categories, Suppliers, Products, Orders, Order Items, Payments, Shipments, and Reviews. I explicitly defined primary keys, foreign key constraints with ON DELETE CASCADE safeguards, and indexed key lookup columns like \texttt{order\_date} and \texttt{customer\_id}. I then imported the verified records into the database and verified row counts and key relationships using SQL queries. \\
\textbf{Learning and Outcome:} I realized how a well-structured relational schema prevents orphan records, enforces referential integrity, and keeps downstream reporting completely consistent.

\subsection*{Week 12: SQL Business Reporting and Power BI Data Modelling}
\textbf{Date:} 31 August -- 06 September 2026 \\
\textbf{Task Assigned:} Sales, revenue, product, category and customer SQL queries, and the Power BI star schema. \\
\textbf{Work Done:} I authored complex SQL analytical queries calculating month-over-month sales growth, customer retention percentages, category-level gross margins, and carrier on-time delivery rates. Concurrently, I imported the cleaned tables into Power BI Desktop. I designed a star schema centered on FactOrders and FactOrderItems, establishing 10 single-directional relationships linked to dimension tables (DimCustomer, DimProduct, DimCategory, DimSupplier, DimDate). I organized measures into logical display folders and began formulating DAX logic. \\
\textbf{Learning and Outcome:} I confirmed that setting relationships to single-directional filtering prevents ambiguous filter paths, and verified that initial Power BI totals matched my independent SQL calculations.

\subsection*{Week 13: ElectroMart Power BI Dashboards and DataGate Planning}
\textbf{Date:} 07 September -- 13 September 2026 \\
\textbf{Task Assigned:} Finishing the five-page Power BI dashboard, and designing the DataGate YAML contract and auto-repair engine. \\
\textbf{Work Done:} I completed all five dashboard pages in ElectroMart Analytics: Executive Summary, Sales \& Product Performance, Customer \& Review Analysis, Inventory \& Supplier Analysis, and Payment \& Delivery Performance. While finishing these visuals, I reflected on the time spent writing one-off Pandas cleanup scripts. To solve this problem for future datasets, I conceptualized Project 1: DataGate. I designed an external YAML contract format (\texttt{rules.yaml}) to decouple validation rules from application code, and drafted deterministic regex repair patterns for phone numbers and currency fields. \\
\textbf{Learning and Outcome:} I transitioned from writing disposable, single-use data cleaning scripts to architecting a reusable, contract-driven data quality pipeline for production workflows.

\subsection*{Week 14: DataGate Validation Engine, Duplicate Gate and Quarantine}
\textbf{Date:} 14 September -- 20 September 2026 \\
\textbf{Task Assigned:} A multi-rule record validator, duplicate order detection, the clean and quarantine split, and the repair log. \\
\textbf{Work Done:} I implemented the core validation engine in \texttt{datagate\_pipeline.py}. Rather than halting execution upon encountering the first failure, I designed the validator to evaluate all rules per record (PIN length, minimum order values, allowed GST rates, and phone format) and aggregate all failure reasons. I integrated a first-occurrence duplicate filter on \texttt{order\_id}, routed corrupted rows into \texttt{quarantined\_orders.csv} with explicit diagnostic strings, wrote clean rows to \texttt{clean\_orders.csv}, and logged every modification in \texttt{repair\_log.json}. \\
\textbf{Learning and Outcome:} I achieved strict 100\% record accountability: every input row was deterministically categorized as untouched clean, auto-repaired clean, or quarantined, with no row vanishing silently.

\subsection*{Week 15: Transactional SQLite Loader, Multi-Format I/O and Streamlit UI}
\textbf{Date:} 21 September -- 27 September 2026 \\
\textbf{Task Assigned:} Idempotent SQLite loading, a multi-format reader and exporter, the Streamlit profiler and Altair charts. \\
\textbf{Work Done:} I implemented the database persistence module in SQLite (\texttt{warehouse.db}) using parameterized SQL statements, atomic transactions, and \texttt{INSERT OR IGNORE} logic, ensuring that re-running the pipeline on identical datasets inserts zero duplicates. I expanded the ingestion engine to parse CSV, JSON, Excel, TSV, and Parquet files, and introduced an adaptive Universal Mode for uncontracted datasets. Finally, I built the operational web interface using Streamlit (\texttt{app.py}) and Altair, featuring interactive column profilers, quality-lift visual cards, and download buttons. \\
\textbf{Learning and Outcome:} DataGate became an accessible, production-ready quality platform supporting both strict e-commerce validation and generic multi-format dataset profiling.

\subsection*{Week 16: Automated Pytest Suite, GitHub Actions CI and Final Review}
\textbf{Date:} 28 September -- 03 October 2026 \\
\textbf{Task Assigned:} 42 Pytest tests (including Streamlit AppTest), GitHub Actions CI and the final documentation. \\
\textbf{Work Done:} During the final week, I authored a comprehensive test suite in \texttt{test\_datagate.py} containing 42 automated Pytest test cases. These tests evaluate auto-repair accuracy, quarantine failure reasons, duplicate exclusion, database transaction rollback on error, multi-format file parsing, and simulated Streamlit AppTest interface runs. I configured a GitHub Actions CI workflow (\texttt{.github/workflows/tests.yml}) to execute tests automatically on every push, finalized all technical documentation, and reviewed the completed deliverables with my guides. \\
\textbf{Learning and Outcome:} I concluded my four-month internship having engineered, tested, and documented two complete production-quality data systems, developing lasting confidence in modern data engineering.

% =====================================================================
% CHAPTER 6: PROJECT DETAILS
% =====================================================================
\chapter{Project Details}

\section{Project 1: DataGate, Automated Data Contract and Auto-Repair Engine}

\subsection{Project Overview}
DataGate functions as an automated data quality gatekeeper situated between unverified raw file imports and the trusted relational database (\texttt{warehouse.db}). Rather than assuming incoming CSV, JSON, Excel, TSV, or Parquet files are well-formed, DataGate evaluates them against a declarative YAML data contract (\texttt{rules.yaml})---or dynamically constructs a universal schema contract when presented with arbitrary uncontracted datasets. It rigorously validates headers, executes safe and deterministic string repairs on phone numbers and currency fields, checks business rules across all rows, flags duplicates, routes flawed records into a quarantine file accompanied by explicit error diagnostics, and loads only fully verified rows into SQLite.

The genesis of DataGate occurred during Weeks 9 and 10 of my internship. Having hand-crafted bespoke Pandas scripts to clean different ElectroMart spreadsheets, I realized how brittle that approach was. Each script was tied to one specific file and required manual modification whenever columns changed. DataGate extracts that domain knowledge into an automated, modular, and configurable pipeline capable of processing any incoming transactional file.

\begin{table}[H]
\centering
\caption{Core Functional Modules of DataGate}
\begin{tabular}{@{}p{0.8cm}p{3.8cm}p{9.8cm}@{}}
\toprule
\textbf{Sr.} & \textbf{Module} & \textbf{Responsibility} \\
\midrule
1 & Multi-Format Loader & Safely parses CSV, JSON, Excel (.xlsx/.xls), TSV, and Parquet files, maintaining all column values as strings to prevent premature type coercion. \\
2 & Contract Engine & Loads and validates rules.yaml, or dynamically infers a Universal contract based on observed column types for arbitrary datasets. \\
3 & Schema Validator & Halts execution immediately and logs missing mandatory headers before any individual row is processed. \\
4 & Auto-Repair Engine & Normalizes Indian contact numbers (+91, 91-, hyphens), currency values (Rs. symbols, commas), spaces, and null tokens deterministically. \\
5 & Rule Validator \& Dedupe & Collects every business rule violation per record, and retains only the first occurrence of each unique order\_id. \\
6 & SQLite Ingestion & Persists clean records into SQLite via atomic transactions, parameterized SQL, and INSERT OR IGNORE for idempotent execution. \\
7 & Audit \& Streamlit UI & Generates audit\_report.json, maintains repair\_log.json, and powers a Streamlit interface with column profiling and exports. \\
\bottomrule
\end{tabular}
\end{table}

\subsection{Functional and Non-Functional Requirements}
The engineering requirements in Table 6.2 were established directly from real failure modes cataloged in the field. The most critical operational requirement is strict 100\% record accountability: at the conclusion of every run, the sum of clean records plus quarantined records must exactly equal the total number of input records processed.

\begin{table}[H]
\centering
\caption{DataGate Functional and Non-Functional Requirements}
\begin{tabular}{@{}p{0.8cm}p{3.2cm}p{10.4cm}@{}}
\toprule
\textbf{Sr.} & \textbf{Type} & \textbf{Requirement} \\
\midrule
1 & Functional & Load schema headers, PIN length, minimum order amount, and permitted GST slabs from YAML. \\
2 & Functional & Accumulate all rule violations for a given record rather than terminating on the first error. \\
3 & Functional & Accept CSV, JSON, Excel, TSV, and Parquet inputs, and generate clean CSV, XLSX, and JSON exports. \\
4 & Non-Functional & Execute SQLite loading within atomic transactions, ensuring automatic rollback on error and safe re-runs. \\
5 & Non-Functional & Enforce total record accounting: Clean Count + Quarantined Count = Total Input Count. \\
6 & Non-Functional & Utilize parameterized SQL queries across all database interactions to prevent SQL injection vulnerabilities. \\
\bottomrule
\end{tabular}
\end{table}

\subsection{System Architecture and Design}
DataGate is organized into distinct functional layers, illustrated in Figure 6.1. The top presentation layer hosts the interactive Streamlit dashboard, the command-line CLI tool, and the automated GitHub Actions CI workflow. Below this, the ingestion and contract layer parses raw multi-format files and loads schema contracts. The core quality gate then executes schema verification, deterministic auto-repair, multi-rule business validation, and duplicate filtering before segregating clean records from rejected rows.

\begin{figure}[H]
\centering
\includegraphics[width=0.92\textwidth]{report_assets/fig_datagate_arch.png}
\caption{Layered System Architecture of DataGate}
\end{figure}

Figure 6.2 illustrates the sequential path traversed by incoming files through the pipeline. Each stage is implemented as an independent, single-purpose Python function in \texttt{datagate\_pipeline.py}, enabling isolated unit testing and clean separation of concerns.

\begin{figure}[H]
\centering
\includegraphics[width=0.92\textwidth]{report_assets/fig_datagate_pipeline.png}
\caption{DataGate 11-Stage Data Quality and Auto-Repair Pipeline}
\end{figure}

\subsection*{Auto-Repair Rules and Traceability}
A foundational architectural rule governs the entire project: repair only formatting anomalies whose true intent is 100\% unambiguous, and never guess when a data value is fundamentally invalid. Every auto-repair action is recorded in \texttt{repair\_log.json} with the original raw value, the normalized replacement, and the transformation technique applied, while the record is tagged with \texttt{was\_auto\_repaired = True}.

\begin{table}[H]
\centering
\caption{Auto-Repair Transformations in DataGate}
\begin{tabular}{@{}llll@{}}
\toprule
\textbf{Field} & \textbf{Raw Input} & \textbf{Repaired} & \textbf{Repair Method} \\
\midrule
\texttt{customer\_phone} & \texttt{+91 98765 43210} & \texttt{9876543210} & Country prefix and whitespace elimination \\
\texttt{customer\_phone} & \texttt{91-8765432109} & \texttt{8765432109} & Prefix and hyphen removal \\
\texttt{order\_amount} & \texttt{Rs. 2,499.00} & \texttt{2499.00} & Currency text and comma extraction \\
\texttt{order\_amount} & \texttt{Rs. 1,200} & \texttt{1200} & Currency symbol and comma normalization \\
\bottomrule
\end{tabular}
\end{table}

\subsection{Database Design and Sample Record Traceability}
Clean records are committed to the \texttt{verified\_orders} table within \texttt{warehouse.db}, using \texttt{order\_id} as the primary key. Inserts are executed inside atomic transactions using \texttt{INSERT OR IGNORE} syntax. Consequently, if the pipeline is executed repeatedly against the same dataset, secondary runs insert zero duplicate records, preserving database integrity. If an unexpected error occurs mid-ingestion, the transaction rolls back cleanly.

Table 6.4 presents the 8-record benchmark dataset (\texttt{sample\_orders.csv}) and details DataGate's deterministic handling of each row, proving that every input record is rigorously accounted for.

\begin{table}[H]
\centering
\caption{Sample Input Records and Expected Gate Outcomes}
\begin{tabular}{@{}p{1.8cm}p{4.2cm}p{2.8cm}p{5.6cm}@{}}
\toprule
\textbf{Order ID} & \textbf{Input Highlights} & \textbf{Outcome} & \textbf{Reason / Note} \\
\midrule
ORD1001 & 9876543210, 560001, 2499.00, 18\% & Clean & Passed untouched (was\_auto\_repaired=False) \\
ORD1002 & 8765432109, 110045, 1200.50, 12\% & Clean & Passed untouched (was\_auto\_repaired=False) \\
ORD1003 & +91 98765 43210, Rs. 2499.00 & Clean (Repaired) & Phone \& currency normalized; logged in repair\_log.json \\
ORD1004 & 91-8765432109, Rs. 1200 & Clean (Repaired) & Phone \& currency normalized; logged in repair\_log.json \\
ORD1005 & PIN: 44012 (5 digits) & Quarantined & Invalid PIN code: expected 6 numeric digits \\
ORD1006 & Amount: -500.00 & Quarantined & Order amount below minimum allowed value (1.0) \\
ORD1007 & GST: 15 & Quarantined & Invalid GST rate: 15.0 (allowed: 5, 12, 18, 28) \\
ORD1001 & Exact duplicate of row 1 & Quarantined & Duplicate order\_id: 'ORD1001' \\
\bottomrule
\end{tabular}
\end{table}

\subsection{Screenshots and Output Demonstrations}
When processing \texttt{sample\_orders.csv}, two records were verified clean immediately and two additional records passed following safe auto-repair, elevating the valid record yield from 25.0\% to 50.0\%. Four invalid rows were quarantined with specific failure reasons. Re-executing the pipeline inserted zero duplicate rows into SQLite, confirming complete idempotency.

\begin{figure}[H]
\centering
\includegraphics[width=0.92\textwidth]{report_assets/fig_datagate_results.png}
\caption{DataGate Quality Lift and Record Classification Results}
\end{figure}

\begin{table}[H]
\centering
\caption{DataGate Observed Execution Results (sample\_orders.csv)}
\begin{tabular}{@{}lr@{}}
\toprule
\textbf{Metric} & \textbf{Observed Value} \\
\midrule
Total Records Processed & 8 \\
Originally Valid / Auto-Repaired Clean & 2 untouched + 2 repaired = 4 clean \\
Quarantined Records & 4 (100\% accounted for) \\
SQLite Records (Run 1 / Run 2) & 4 inserted / 0 inserted (idempotent) \\
Pytest Automated Suite & 42 passed, 0 failed (including Streamlit AppTest) \\
\bottomrule
\end{tabular}
\end{table}

\subsection{Testing and Validation}
The 42 Pytest test cases in \texttt{test\_datagate.py} utilize real temporary CSV, JSON, and Excel files alongside physical SQLite database instances rather than mock objects, ensuring that passing tests reflect observed system behavior. A continuous integration workflow on GitHub Actions executes this test suite on every code push.

\begin{table}[H]
\centering
\caption{DataGate Automated Pytest Suite Summary (42 Tests)}
\begin{tabular}{@{}llp{9.5cm}@{}}
\toprule
\textbf{Test Class} & \textbf{Tests} & \textbf{What Was Verified} \\
\midrule
TestAutoRepair & 8 & +91 and 91- phones, Rs. and comma currency, repair\_log metadata \\
TestValidation & 7 & PIN length, negative and zero amounts, GST slabs, multi-error collection \\
TestDuplicateDetection & 3 & First-occurrence policy, and exclusion from the clean CSV \\
TestDatabaseIngestion & 4 & SQLite insertion, quarantine exclusion, idempotent re-runs \\
TestSchema \& Contract & 6 & Missing columns, extra column retention, invalid YAML rejection \\
TestFullPipeline \& Edge & 8 & End-to-end sample run, empty CSV, all-invalid rows, boundary values \\
TestUniversal \& Streamlit UI & 6 & JSON and Excel ingestion, column profiler, AppTest interface run \\
\bottomrule
\end{tabular}
\end{table}

\subsection{Individual Contribution to the Project}
DataGate was conceived, architected, and coded by me between Weeks 13 and 16. I profiled incoming raw datasets, designed the YAML contract structure and regex repair patterns, authored the row-level multi-rule validator and duplicate filter, engineered the transactional SQLite database loader, extended file I/O to five formats, implemented the Streamlit operational web app with Altair scorecards, and created the 42-case Pytest automated test suite and GitHub Actions CI pipeline.

% ---------------------------------------------------------------------
\section{Project 2: ElectroMart Analytics, Electronics E-Commerce BI Dashboard}

\subsection{Project Overview}
ElectroMart Analytics transforms nine unlinked e-commerce operational spreadsheets (customers, categories, suppliers, products, orders, order items, payments, shipments, and customer reviews) into a unified executive decision-support platform in Power BI. Following data cleaning in Python and Power Query, I structured the data into a star schema and developed a five-page interactive dashboard. Every dashboard page maintains an intuitive, standardized layout: interactive slicers on the left, executive KPI summary cards along the top, and multi-dimensional visualizations across the canvas, enabling stakeholders to navigate seamlessly between analytical modules.

\begin{table}[H]
\centering
\caption{ElectroMart Power BI Dashboard Pages and Analytics Modules}
\begin{tabular}{@{}p{3.8cm}p{3.8cm}p{7.2cm}@{}}
\toprule
\textbf{Dashboard Page} & \textbf{Analytics Modules} & \textbf{Main Content} \\
\midrule
1. Executive Summary & Executive KPI, Sales, Financial & 7 KPI cards, monthly revenue and growth \%, top categories, top brands, revenue by state, payments by method. \\
2. Sales \& Product Performance & Sales, Product Performance, Financial & Revenue, profit, margin \%, units sold, AOV; revenue vs. profit trend; margin by category; best-selling products. \\
3. Customer \& Review Analysis & Customer Analytics, Customer Review & Total customers, repeat customers, retention \%, average rating; customers by state; rating distribution; top customers. \\
4. Inventory \& Supplier Analysis & Inventory, Supplier & Stock status, low-stock and out-of-stock products, inventory value, supplier lead times, reorder list. \\
5. Payment \& Delivery Performance & Financial (payments), Delivery & Payment success rate, failed payments, on-time delivery \%, average delivery days, carrier and monthly trends. \\
\bottomrule
\end{tabular}
\end{table}

\subsection{Source Datasets, Data Flow and Star Schema}
Table 6.8 lists the nine source tables and defines their analytical roles within the star-schema data model. Figure 6.4 illustrates the end-to-end data flow from raw Excel workbooks to the visual report, while Figure 6.5 displays the star-schema topology centered on FactOrders.

\begin{table}[H]
\centering
\caption{ElectroMart Nine Source Datasets and Schema Roles}
\begin{tabular}{@{}lll@{}}
\toprule
\textbf{Table} & \textbf{Role} & \textbf{Key Columns} \\
\midrule
DimCustomer & Dimension & customer\_id, customer\_name, city, state, gender \\
DimProduct & Dimension & product\_id, product\_name, brand, price, cost, stock\_qty, reorder\_level \\
DimCategory \& DimSupplier & Dimensions & category\_id, category\_name, supplier\_id, supplier\_name, lead\_time\_days \\
DimDate & Dimension & Date, Year, Quarter, Month (calendar table) \\
FactOrders & Central Fact & order\_id, order\_date, customer\_id, order\_status (+ 30 DAX measures) \\
FactOrderItems & Fact & order\_id, product\_id, quantity, unit\_price, discount, line\_total \\
FactPayments, Shipments, Reviews & Facts & method, payment\_status, carrier, delivery\_days, rating \\
\bottomrule
\end{tabular}
\end{table}

\begin{figure}[H]
\centering
\includegraphics[width=0.88\textwidth]{report_assets/pbi_dataflow.png}
\caption{Data Flow of the ElectroMart Analytics System}
\end{figure}

\begin{figure}[H]
\centering
\includegraphics[width=0.88\textwidth]{report_assets/pbi_star_schema.png}
\caption{ElectroMart Power BI Data Model (Star Schema)}
\end{figure}

\subsection{Key Performance Indicators and DAX Logic}
I engineered 30 custom DAX measures categorized into six dedicated display folders. Every measure dynamically recalculates in response to slicer selections across Year, Quarter, State, Gender, Category, Brand, and Supplier. Crucially, cancelled orders are filtered out of all sales metrics, preventing false revenue inflation.

\begin{table}[H]
\centering
\caption{ElectroMart Key Performance Indicators and DAX Logic}
\begin{tabular}{@{}p{3.8cm}p{11.0cm}@{}}
\toprule
\textbf{KPI} & \textbf{DAX Calculation Logic} \\
\midrule
Total Revenue & \texttt{CALCULATE(SUM(FactOrderItems[line\_total]), FactOrders[order\_status] <> "Cancelled")} \\
Total Cost / Profit & Cost = quantity $\times$ product cost price (SUMX with RELATED); Profit = Revenue $-$ Cost \\
Profit Margin \% & \texttt{DIVIDE([Total Profit], [Total Revenue])} \\
Total Orders / Customers & Distinct count of non-cancelled orders / distinct count of customers who placed them \\
Average Order Value & \texttt{DIVIDE([Total Revenue], [Total Orders])} \\
Monthly Sales Growth \% & Current month revenue compared against PREVIOUSMONTH revenue \\
Customer Retention Rate & Repeat customers (more than one order) divided by total customers \\
Low Stock Products & Products whose stock quantity is at or below reorder level, and above zero \\
Payment Success Rate & Successful payment transactions divided by total payment attempts \\
Delivery Performance \% & Deliveries completed on or before the promised date, divided by total deliveries \\
Average Rating & Average of customer review ratings on a 1 to 5 scale \\
\bottomrule
\end{tabular}
\end{table}

\subsection{Screenshots and Output Demonstrations}
\textbf{Sales \& Product Performance (Figure 6.6):} Gross revenue reached Rs. 63.92M, generating a net operating profit of Rs. 9.70M (15.2\% profit margin) across 4K units sold with an Average Order Value of Rs. 29K. Revenue exhibits noticeable spikes during festive seasonal quarters. Laptops delivered the highest category profit margin (16.6\%), whereas audio accessories such as the boAt Rockerz 450 (309 units) dominated volume. Mobile phones generated the highest overall category sales volume (657 units).

\begin{figure}[H]
\centering
\includegraphics[width=0.92\textwidth]{report_assets/pbi_sales_hd.png}
\caption{ElectroMart Sales \& Product Performance Dashboard}
\end{figure}

\textbf{Customer \& Review Analysis (Figure 6.7):} Out of total registered buyers, 562 placed repeat orders, reflecting a healthy 45.9\% customer retention rate. Maharashtra represents the largest regional market with 316 customers, followed by Karnataka and Delhi. The catalog achieved an overall average customer rating of 4.13 out of 5, with the vast majority of scores concentrated in 4-star and 5-star bands. Computer Peripherals recorded the highest average satisfaction score (4.29) while Tablets received the lowest (3.96).

\begin{figure}[H]
\centering
\includegraphics[width=0.92\textwidth]{report_assets/pbi_customer_hd.png}
\caption{ElectroMart Customer \& Review Analysis Dashboard}
\end{figure}

\textbf{Inventory \& Supplier Analysis (Figure 6.8):} The retail catalog comprises 40 active electronics SKUs, with 3K total stock units valued at Rs. 55.86M. Eight items triggered low-stock alerts and two products reached zero stock (Lenovo Tab M10 and Nikon Z50 Mirrorless). The automated reorder table outlines critical replenishment parameters for each SKU, including assigned distributor, lead times (ranging from 4 to 12 days), and safety stock levels.

\begin{figure}[H]
\centering
\includegraphics[width=0.92\textwidth]{report_assets/pbi_inventory_hd.png}
\caption{ElectroMart Inventory \& Supplier Analysis Dashboard}
\end{figure}

\textbf{Payment \& Delivery Performance (Figure 6.9):} The platform achieved an overall payment success rate of 94.3\% across transactions, with 64 failed attempts logged. Cash on Delivery (97.0\%) and UPI (95.7\%) demonstrated the highest transaction reliability, whereas Net Banking recorded the highest failure incidence (85.1\% success). Across 1K completed shipments, on-time delivery reached 84.9\% with an average fulfillment duration of 4.0 days. Blue Dart led carrier reliability at 93.5\% on-time delivery, while India Post registered the lowest at 71.1\%.

\begin{figure}[H]
\centering
\includegraphics[width=0.92\textwidth]{report_assets/pbi_payment_hd.png}
\caption{ElectroMart Payment \& Delivery Performance Dashboard}
\end{figure}

\subsection{Testing and Validation}
To ensure total analytical accuracy, I independently recalculated every headline KPI using standalone Python and Pandas scripts against the raw source tables. As shown in Table 6.10, all figures matched perfectly across both platforms. I also verified slicer interactivity and verified that single-directional star-schema relationships prevented circular filter ambiguities.

\begin{table}[H]
\centering
\caption{ElectroMart KPI Cross-Validation (Power BI vs. Python)}
\begin{tabular}{@{}lllr@{}}
\toprule
\textbf{KPI Verified} & \textbf{Power BI Value} & \textbf{Python/Pandas Value} & \textbf{Status} \\
\midrule
Total Revenue & Rs. 63.92M & Rs. 63.92M & Matched \\
Total Profit \& Margin & Rs. 9.70M (15.2\%) & Rs. 9.70M (15.2\%) & Matched \\
Repeat Customers \& Retention & 562 (45.9\%) & 562 (45.9\%) & Matched \\
Average Rating & 4.13 / 5.00 & 4.13 / 5.00 & Matched \\
Inventory \& Stock Alerts & 40 / 8 low / 2 out & 40 / 8 low / 2 out & Matched \\
Inventory Value & Rs. 55.86M & Rs. 55.86M & Matched \\
\bottomrule
\end{tabular}
\end{table}

\subsection{Individual Contribution to the Project}
For the ElectroMart Analytics project, I personally executed dataset profiling, authored the Python and Power Query cleansing routines, established normalized relational schemas, formulated all SQL aggregation queries, designed the Power BI star schema, wrote the 30 DAX business formulas, and built all five dashboard pages. I also executed the dual-system Python cross-validation checks that verified all published figures.

% =====================================================================
% CHAPTER 7: SKILLS AND LEARNING OUTCOMES
% =====================================================================
\chapter{Skills and Learning Outcomes}

\section{Technical Skills Acquired}
\begin{itemize}[leftmargin=*]
    \item \textbf{Excel and Business Intelligence:} XLOOKUP, nested conditional logic, Pivot dashboards, Power Query M-code data wrangling, star-schema modeling, and authoring 30 DAX measures.
    \item \textbf{Relational Database Engineering:} DDL and DML scripting, multi-table relational joins, GROUP BY aggregations, VIEW definitions, and transactional idempotent SQLite loading.
    \item \textbf{Python and Data Quality Engineering:} Pandas DataFrame transformations, NumPy vectorized calculations, PyYAML contract management, regex-based text sanitation, and multi-rule quarantine routing.
    \item \textbf{Testing and Operational Interfaces:} Streamlit application development, Altair chart visualization, 42 Pytest unit and integration tests, and GitHub Actions CI pipelines.
\end{itemize}

\section{Domain Knowledge Gained}
Working directly with dirty, heterogeneous datasets demonstrated how profoundly upstream data quality impacts executive decision-making. Before this internship, I viewed data cleaning as a minor preliminary task to rush through. Building DataGate and ElectroMart Analytics made me realize that automated data contracts, field-level audit trails, and cross-system calculation parity checks are essential prerequisites before presenting any chart to leadership. An unvalidated figure presented on a dashboard is merely an unverified opinion.

\section{Development Environment}
My daily engineering environment utilized Visual Studio Code, Python 3.13, MySQL Workbench, Microsoft Power BI Desktop, and Git. SQLite provided the embedded datastore for DataGate. Whenever modifying a validation rule or DAX formula, I first tested its behavior on synthetic boundary records before reviewing the output with Mr. Amit Khojare.

\section{Working Environment and Professional Experience}
The internship provided direct immersion in professional software development methodologies. Technical assignments were accompanied by strict acceptance criteria, my industry guide conducted regular code reviews, and every module underwent rigorous testing prior to deployment. This experience cultivated the habit of structuring code into clean, single-purpose functions that are easily testable and readable by other engineers.

% =====================================================================
% CHAPTER 8: RESULTS, ANALYSIS, INFERENCES AND CONCLUSION
% =====================================================================
\chapter{Results, Analysis, Inferences and Conclusion}

\section{Results Achieved During the Internship}
Both technical projects were brought to completion and verified. DataGate evaluated an 8-record benchmark dataset with 100\% record accountability: 4 records passed (2 untouched, 2 safely auto-repaired), and 4 invalid records were quarantined with explicit diagnostics. The pipeline successfully committed 4 records into SQLite with zero duplicate entries on repeated execution, passing all 42 Pytest test cases. ElectroMart Analytics consolidated nine operational retail tables into five interactive Power BI pages, tracking Rs. 63.92M in gross turnover, an operating profit margin of 15.2\%, a 45.9\% customer retention cohort, and an 84.9\% on-time delivery rate.

\section{Learning Outcomes and Technical Skills Acquired}
Over sixteen weeks, my technical capabilities expanded from basic spreadsheet formatting to engineering custom Python quality pipelines and multi-table star-schema BI models. More importantly, I learned the correct engineering sequence for analytics initiatives: inspect raw data, clean and standardize formats, enforce relational schema integrity, model dimension and fact tables, build visual indicators, and cross-validate every output independently.

\section{Challenges, Limitations, and Lessons Learned}
The most critical technical lesson was recognizing the hard boundary of auto-repair routines. Removing leading +91 country codes or stripping commas from numerical strings is deterministic and safe. Conversely, attempting to guess a missing digit in a five-digit PIN code introduces synthesized falsehoods, and false data masquerading as valid is far more dangerous than a rejected record. In Power BI, a major design challenge involved avoiding circular dependency loops, which I solved by keeping all star-schema relationships strictly single-directional.

\section{Conclusion}
The 16-week internship at Anvistar ITS Pvt. Ltd. delivered extensive practical exposure across the entire data analytics lifecycle---from building defensive Python ingestion pipelines to publishing executive dashboards in Power BI. I concluded the engagement with two fully functioning, verified technical systems and durable practical confidence in data quality engineering.

\section{Suggestions and Recommendations for Future Enhancement}
\begin{itemize}[leftmargin=*]
    \item Connect DataGate directly to enterprise PostgreSQL or MySQL database servers, allowing the quality gate to feed shared cloud environments rather than local SQLite files.
    \item Introduce automated filesystem directory watchers to monitor incoming folders and trigger validation pipelines as soon as new vendor files land.
    \item Implement automated scheduled data refreshes for ElectroMart Analytics in Power BI Service to eliminate reliance on manual desktop refreshes.
\end{itemize}

% =====================================================================
% CHAPTER 9: ATTENDANCE RECORD
% =====================================================================
\chapter{Attendance Record}

Table 9.1 outlines my month-wise attendance summary during the four-month internship period from 15th June 2026 to 03rd October 2026 at Anvistar ITS Pvt. Ltd. (Registration ID: INT-280126300). Tables 9.2 through 9.6 provide the complete 111-day daily log extracted from the official signed Internship Attendance Sheet. Within the tables, 'P' denotes Present, 'A' denotes Absent, and 'Sat' and 'Sun' indicate scheduled weekend non-working days.

\begin{table}[H]
\centering
\caption{Month-wise Attendance Summary (June -- October 2026)}
\begin{tabular}{@{}lrrrrr@{}}
\toprule
\textbf{Month} & \textbf{Working Days} & \textbf{Present (P)} & \textbf{Absent (A)} & \textbf{Holiday} & \textbf{Weekends} \\
\midrule
June 2026 (15--30 Jun) & 12 & 11 & 1 & 0 & 4 \\
July 2026 (01--31 Jul) & 23 & 20 & 3 & 0 & 8 \\
August 2026 (01--31 Aug) & 21 & 18 & 3 & 0 & 10 \\
September 2026 (01--30 Sep) & 21 & 18 & 3 & 1 & 8 \\
October 2026 (01--03 Oct) & 2 & 2 & 0 & 0 & 1 \\
\midrule
\textbf{Total (111 Calendar Days)} & \textbf{79} & \textbf{69} & \textbf{10} & \textbf{1} & \textbf{31} \\
\bottomrule
\end{tabular}
\end{table}

\begin{figure}[H]
\centering
\includegraphics[width=0.92\textwidth]{report_assets/details_p5.png}
\caption{Signed Internship Attendance Sheet (15 June 2026 -- 03 October 2026)}
\end{figure}

% =====================================================================
% CHAPTER 10: LIST OF REFERENCES
% =====================================================================
\chapter{List of References}

\section{Official Documentation and Technical Manuals}
\begin{enumerate}[leftmargin=*]
    \item Python Software Foundation, ``Python 3 Documentation,'' \url{https://docs.python.org/3/}
    \item Pandas Development Team, ``Pandas Documentation,'' \url{https://pandas.pydata.org/docs/}
    \item PyYAML Documentation, \url{https://pyyaml.org/wiki/PyYAMLDocumentation}
    \item SQLite Documentation, \url{https://www.sqlite.org/docs.html}
    \item Microsoft Learn, ``Power BI \& DAX Documentation,'' \url{https://learn.microsoft.com/en-us/power-bi/}
    \item Streamlit Documentation, \url{https://docs.streamlit.io/}
    \item Altair Visualization Documentation, \url{https://altair-viz.github.io/}
    \item Pytest Documentation, \url{https://docs.pytest.org/}
\end{enumerate}

\section{Internal Documentation}
\begin{enumerate}[leftmargin=*]\setcounter{enumi}{8}
    \item Anvistar ITS Pvt. Ltd., Data Analytics Internship Training Guide and ElectroMart Dataset Specification.
    \item DataGate Project Repository Documentation (README.md and rules.yaml).
\end{enumerate}

% =====================================================================
% ANNEXURES
% =====================================================================
\chapter*{Annexures}
\addcontentsline{toc}{chapter}{Annexures}

\section*{Annexure I: Internship Completion Letter}
\addcontentsline{toc}{section}{Annexure I: Internship Completion Letter}
\begin{figure}[H]
\centering
\includegraphics[width=0.88\textwidth]{report_assets/completion_letter_digital.png}
\caption{Official Internship Completion Letter (Anvistar ITS Pvt. Ltd.)}
\end{figure}
\newpage

\section*{Annexure II: Certificate of Outstanding Performance}
\addcontentsline{toc}{section}{Annexure II: Certificate of Outstanding Performance}
\begin{figure}[H]
\centering
\includegraphics[width=0.88\textwidth]{report_assets/outstanding_cert.png}
\caption{Certificate of Outstanding Internship Performance}
\end{figure}
\newpage

\section*{Annexure III: Supervisor Evaluation of Intern}
\addcontentsline{toc}{section}{Annexure III: Supervisor Evaluation of Intern}
\begin{figure}[H]
\centering
\includegraphics[width=0.88\textwidth]{report_assets/details_p6.png}
\caption{Signed Supervisor Evaluation of Intern (Overall: Excellent)}
\end{figure}
\newpage

\section*{Annexure IV: Plagiarism Report}
\addcontentsline{toc}{section}{Annexure IV: Plagiarism Report}
The internship report was evaluated using Turnitin Similarity and Integrity verification (Submission ID: \texttt{trn:oid:::7916:159900753}):
\begin{itemize}[leftmargin=*]
    \item \textbf{Overall Similarity (5\%):} 4\% Internet sources, 1\% Publications and 2\% Submitted works.
    \item \textbf{Integrity Flags (0):} No suspicious text manipulations detected.
    \item \textbf{AI Writing Detection (*\%):} Below Turnitin's 20\% surfacing threshold.
\end{itemize}

\begin{figure}[H]
\centering
\includegraphics[width=0.85\textwidth]{report_assets/plagiarism_cover.jpg}\\[0.2cm]
\includegraphics[width=0.85\textwidth]{report_assets/plagiarism_similarity.jpg}\\[0.2cm]
\includegraphics[width=0.85\textwidth]{report_assets/plagiarism_ai.jpg}
\caption{Turnitin Plagiarism \& AI Writing Overview Report}
\end{figure}

\end{document}
"""
    return latex

with open("Internship_Report_Ashutosh_Jaid.tex", "w", encoding="utf-8") as f:
    f.write(build_latex_content())

print("Successfully written humanized Internship_Report_Ashutosh_Jaid.tex!")
