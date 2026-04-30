# Organ Share - Organ Donation Management System

Organ Share is a comprehensive web application designed to streamline the process of organ donation and transplantation. It serves as a bridge between organ donors, recipients, and medical professionals, ensuring a transparent and efficient coordination process.

## 🌟 Key Features

### 👥 User Roles
- **Admin**: Manages the platform, approves/rejects registrations for doctors, donors, and recipients, and monitors overall activity.
- **Doctor**: Manages availability slots, views assigned appointments, and accesses donor information.
- **Donor**: Registers for organ donation, specifies donation types (Liver, Kidney, After-death), and tracks their status.
- **Recipient**: Searches for available doctors, books appointment slots, and provides feedback on services.

### 🛠 Core Functionalities
- **Approval Workflow**: Secure registration process with administrative verification for all users.
- **Smart Scheduling**: Slot-based appointment system where doctors define their availability and recipients book specific time segments.
- **Donation Management**: Detailed tracking of donor capabilities and recipient needs.
- **Feedback System**: Integrated rating and review system to maintain high service standards.
- **Responsive Dashboards**: Tailored interfaces for each user role to manage their specific tasks efficiently.

## 🚀 Tech Stack
- **Backend**: Python / [Django](https://www.djangoproject.com/)
- **Database**: SQLite3 (default)
- **Frontend**: HTML5, CSS3, JavaScript, Django Templates

## 🔧 Installation & Setup

1. **Clone the repository**:
   ```bash
   git clone https://github.com/[your-username]/Organ_share.git
   cd Organ_share
   ```

2. **Set up a virtual environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   *(Ensure you have Django installed)*
   ```bash
   pip install django
   ```

4. **Run migrations**:
   ```bash
   cd organ
   python manage.py makemigrations
   python manage.py migrate
   ```

5. **Start the development server**:
   ```bash
   python manage.py runserver
   ```

6. **Access the application**:
   Open your browser and go to `http://127.0.0.1:8000/`

## 📂 Project Structure
- `organ/`: Django project root.
- `core/`: Main application logic, including models for Users, Appointments, and Slots.
- `templates/`: HTML templates for the UI.
- `static/`: CSS and JavaScript assets.

## 🤝 Contributing
Contributions are welcome! If you'd like to improve Organ Share, please fork the repository and create a pull request.

## 📄 License
This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
