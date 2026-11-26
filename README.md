# 🏘️ LOCO — Hyperlocal Neighborhood & Society Social Platform

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](https://www.python.org/)
[![Django](https://img.shields.io/badge/Django-5.0-green.svg)](https://www.djangoproject.com/)
[![Tailwind CSS](https://img.shields.io/badge/Tailwind_CSS-CDN-38B2AC.svg)](https://tailwindcss.com/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](#license)

> **Stronger Together, Every Day.**

**LOCO** is a full-stack hyperlocal social networking platform built specifically for Indian neighborhoods, residential societies, apartments, and local communities. It brings neighbors together through a unified digital mohalla featuring community feeds, society groups, local events, business directories, safety alerts, verified domestic help recommendations, instant need requests, and private messaging.

---

## 🌟 Key Features

- **📰 Local Community Feed:** Share neighborhood updates and photos, like posts, and engage in local discussions via comments.
- **🏢 Society Groups:** Create and join verified residential society/apartment communities with dedicated society admins and member rosters.
- **🎉 Local Events:** Discover, organize, and RSVP to neighborhood gatherings, workshops, and society celebrations.
- **🏪 Local Business Directory:** Explore nearby shops, cafes, and neighborhood services listed by local owners.
- **🚨 Safety Center & Local Alerts:** Post real-time "Nearby Right Now" neighborhood updates with urgent alert flagging.
- **🛠️ Verified Help:** Browse and recommend trusted local service providers (maids, plumbers, electricians, etc.) with community ratings.
- **🙋 Need It Now:** Post instant community requests (e.g., borrowing tools or urgent assistance) and track fulfillment.
- **💬 Private Neighbor Chat:** Direct one-on-one messaging between residents.
- **👤 Rich Resident Profiles:** Custom user profiles featuring locality, city, society name, occupation, interests, bio, and verification status.

---

## 🔄 Platform Architecture

```mermaid
flowchart LR
    Resident["👤 Resident (CustomUser)"] --> Feed["📰 Community Feed & Comments"]
    Resident --> Societies["🏢 Society Groups"]
    Resident --> Events["🎉 Local Events"]
    Resident --> Alerts["🚨 Safety Alerts"]
    Resident --> Needs["🙋 Need It Now"]
    Resident --> Help["🛠️ Verified Help"]
    Resident --> Businesses["🏪 Local Businesses"]
    Resident --> Chat["💬 Private Chat"]
```

---

## 🛠️ Tech Stack

- **Backend:** Python 3.10+, Django 5.0.4 (Custom User Model, ORM, Authentication)
- **Frontend:** HTML5, Django Templates, Tailwind CSS (CDN), Lucide Icons
- **Media & Images:** Pillow 10.3.0
- **Database:** SQLite3 (Development)

---

## 🚀 Quick Start & Installation

### 1. Prerequisites
Ensure you have **Python 3.10+** installed on your system.

### 2. Clone the Repository
```bash
git clone https://github.com/Nishant-Wadkar/Loco.git
cd Loco
```

### 3. Set Up Virtual Environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS / Linux
python3 -m venv venv
source venv/bin/activate
```

### 4. Install Dependencies
```bash
pip install -r requirements.txt
```

### 5. Run Migrations & Seed Sample Data (Optional)
```bash
python manage.py migrate
python populate.py
```

### 6. Start the Development Server
```bash
python manage.py runserver
```

Access the application at:
- **Main Web App:** http://127.0.0.1:8000/
- **Admin Panel:** http://127.0.0.1:8000/admin/

---

## 🔐 Demo Credentials (after running `populate.py`)

| Role | Username | Password |
| :--- | :--- | :--- |
| **Admin (Superuser)** | `admin` | `admin123` |
| **Resident** | `rahul` | `password123` |
| **Resident** | `ayesha` | `password123` |
| **Resident** | `rohan` | `password123` |

---

## 📁 Project Structure

```text
loco/
├── core/                  # Feed, societies, events, businesses, alerts, help, needs & chat
├── users/                 # CustomUser model, authentication & profile management
├── loco_project/          # Django project settings & root URL configuration
├── static/                # Static assets & images
├── templates/             # Mobile-first Tailwind CSS HTML templates
├── manage.py              # Django CLI entry point
├── populate.py            # Sample neighborhood data seeder
├── requirements.txt       # Python dependencies
└── .gitignore
```

---

## 📄 License

This project is open-source and available under the [MIT License](https://opensource.org/licenses/MIT).
