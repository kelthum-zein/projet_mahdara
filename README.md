<div align="center">

# 📖 Mahdara Management System

**A role-based platform to manage a Quranic school (Mahdara): students, daily memorization tracking, attendance, evaluations, monthly reports, payments and contributions.**

![FastAPI](https://img.shields.io/badge/FastAPI-Python-009688?logo=fastapi&logoColor=white)
![Flutter](https://img.shields.io/badge/Flutter-Dart-02569B?logo=flutter&logoColor=white)
![Oracle](https://img.shields.io/badge/Oracle-Database-F80000?logo=oracle&logoColor=white)
![Auth](https://img.shields.io/badge/Auth-JWT-000000?logo=jsonwebtokens&logoColor=white)

</div>

---

## 📖 About the Project

Mahdara schools traditionally track memorization (*hifz*) and attendance on paper, and parents have little visibility on their children's progress. **Mahdara Management System** digitizes this workflow: teachers record daily progress and attendance, the system generates monthly reports automatically, and parents follow their children and manage payments and contributions from their phone.

Progress is tracked with the Quranic divisions used in Mahdaras: **Hizb** and **Thum** (a Hizb is split into 8 Thums).

### 🎯 Goals

- Replace paper-based follow-up with a reliable digital record.
- Give teachers fast daily tools (attendance, progression, evaluations).
- Keep parents informed with reports and notifications.
- Give the administration a clear view of students, teachers, payments and contributions.

---

## ✨ Features by Role

### 👨‍💼 Administration
- Dashboard: total students, teachers, and paid payments.
- Manage students, teachers, and parents (create, update, delete).
- Record monthly tuition payments and review them.
- Review contributions and confirm them.
- Consult students' monthly reports.
- Send notifications to users.
- Delegate a teacher's students to another teacher for a given period.

### 👨‍🏫 Teacher (and assistant)
- List assigned students and view their details.
- Set a target progression for each student.
- **Attendance:** record present/absent per day, edit entries with a justification, list who is present on a given date.
- **Daily progression:** record new memorization (*nouveau*) or revision (*révision*) with start/end Hizb and Thum; retrieve the last progression.
- **Weekly evaluations:** score from *Excellent* to *Faible*, with the evaluated Hizb/Thum range and comments.
- **Monthly reports:** one-click generation of attendance rate, start/end position, number of Thums memorized and evaluation scores; the parent is notified automatically.
- Notifications with mark-as-read.

### 👪 Parent
- View their children (access restricted to their own children).
- Follow each child's progression, attendance, evaluations, and monthly reports.
- View and submit payments.
- Make contributions (General, Student aid, Course support, Sadaqa).
- Receive notifications and mark them as read.

### 🔔 Cross-cutting
- Daily / weekly / monthly follow-up cycle (progression → evaluations → report).
- Role-based access control enforced on every route.
- Automatic notifications.

---

## 🛠️ Tech Stack

| Layer | Technologies |
|-------|--------------|
| **Backend** | Python, FastAPI, Uvicorn, Pydantic |
| **Database** | Oracle Database (python-oracledb, parameterized SQL) |
| **Authentication** | JWT (python-jose, HS256, 24h expiry), bcrypt password hashing |
| **Mobile / Frontend** | Flutter (Dart ≥ 3.9), Provider (state management), http, shared_preferences |
| **Configuration** | python-dotenv, `.env` file for secrets |

---

## 📂 Project Structure

```
projet_mahdara/
├── mahdara_backend/
│   ├── main.py              # FastAPI app, CORS, router registration
│   ├── database.py          # Oracle connection (credentials from .env)
│   ├── requirements.txt
│   ├── routers/             # API routes: auth, admin, teacher, parent
│   ├── services/            # Business logic per role
│   ├── models/              # Data access layer (SQL queries per table)
│   ├── schemas/             # Pydantic request/response schemas
│   └── utils/               # JWT/bcrypt helpers, role-based dependencies
│
└── mahdara_frontend/        # Flutter application
    ├── pubspec.yaml
    └── lib/
        ├── main.dart        # Entry point, providers, routes
        ├── auth/            # Login screen
        ├── core/            # API service, token storage, endpoints constants
        ├── models/          # Dart models (student, attendance, progression...)
        ├── teacher/         # Teacher screens, providers, widgets
        ├── admin/           # Admin module (in progress)
        ├── parent/          # Parent module (in progress)
        └── shared/          # Reusable widgets
```

---

## 🔌 API Overview

Interactive documentation is available at `http://localhost:8000/docs` once the server is running.

| Prefix | Access | Main endpoints |
|--------|--------|----------------|
| `/auth` | Public | `POST /auth/login` |
| `/admin` | Admin | `/dashboard`, `/eleves`, `/enseignants`, `/parents`, `/paiements`, `/contributions`, `/rapports`, `/notifications/send`, `/enseignants/deleguer` |
| `/teacher` | Teacher / Assistant | `/eleves`, `/presence`, `/progression`, `/evaluations`, `/rapports`, `/notifications` |
| `/parent` | Parent | `/enfants`, `/enfant/{id}/progression`, `/presences`, `/evaluations`, `/rapports/{mois}/{annee}`, `/paiements`, `/contributions`, `/notifications` |

---

## 🚀 Getting Started

### Prerequisites

- Python 3.10+
- Oracle Database (local or remote) with the application schema created
- Flutter SDK (Dart ≥ 3.9) and Android Studio / an Android device
- Git

### 1. Clone the repository

```bash
git clone https://github.com/<your-username>/projet_mahdara.git
cd projet_mahdara
```

### 2. Backend setup

```bash
cd mahdara_backend

python -m venv venv
source venv/bin/activate        # Linux / macOS
venv\Scripts\activate           # Windows

pip install -r requirements.txt
```

Create a `.env` file inside `mahdara_backend/` (never commit it):

```env
DATABASE_USER=your_oracle_user
DATABASE_PASSWORD=your_oracle_password
DATABASE_DSN=localhost:1521/your_service_name
SECRET_KEY=a-long-random-secret-string
```

Make sure the Oracle schema (tables such as `utilisateurs`, `eleves`, `progression_journaliere`, `rapports_mensuels`, `paiements`, `delegation_enseignant`...) exists, and that at least one `admin` user is created with a bcrypt-hashed password.

Run the server:

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

Check the database connection at `http://localhost:8000/test` and explore the API at `http://localhost:8000/docs`.

### 3. Frontend setup (Flutter)

```bash
cd mahdara_frontend
flutter pub get
```

Set the API address in `lib/core/constants/api_endpoints.dart`:

| Target | `baseUrl` |
|--------|-----------|
| Web / Desktop | `http://localhost:8000/` |
| Android emulator | `http://10.0.2.2:8000/` |
| Physical device | `http://<your-computer-LAN-IP>:8000/` |

Then run:

```bash
flutter run
```

---

## 🔒 Security Notes

- Passwords are hashed with bcrypt; sessions use signed JWT tokens (24h).
- Access is enforced per role through FastAPI dependencies (`admin`, `enseignant`/`assistant`, `parent`).
- A parent can only access their own children's data.
- Database credentials and the JWT secret are loaded from `.env`, which is excluded from version control.

---

## 🗺️ Roadmap

- [x] Backend API for admin, teacher and parent roles
- [x] Teacher mobile module (attendance, progression, evaluations, monthly reports, notifications)
- [ ] Admin mobile screens
- [ ] Parent mobile screens
- [ ] Database schema script (SQL) and Docker setup
- [ ] Automated tests

---

## 🌍 Résumé en français

**Mahdara Management System** est une plateforme de gestion de mahdara (école coranique) : suivi quotidien de la mémorisation (Hizb/Thum), présences, évaluations hebdomadaires, rapports mensuels générés automatiquement, paiements et contributions. Trois rôles : administration, enseignant et parent. Backend FastAPI + Oracle, application mobile Flutter, authentification JWT.

## 🌍 ملخص بالعربية

**نظام إدارة المحظرة** منصة رقمية لمتابعة الطلاب: الحفظ اليومي (حزب/ثُمن)، الحضور، التقييمات الأسبوعية، التقارير الشهرية التلقائية، المدفوعات والمساهمات. يخدم ثلاثة أدوار: الإدارة والمعلم وولي الأمر. الواجهة الخلفية FastAPI مع قاعدة Oracle، وتطبيق جوال بـ Flutter، ومصادقة JWT.

---

## 👩‍💻 Author

**Kelthum** — Information Systems Management graduate, ISCAE Nouakchott

## 📄 License

Developed for academic and learning purposes. All rights reserved by the author.
