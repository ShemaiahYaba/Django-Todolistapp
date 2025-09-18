# Django To-Do List Application - Episode 3

![Django](https://img.shields.io/badge/Django-092E20?style=for-the-badge&logo=django&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-07405E?style=for-the-badge&logo=sqlite&logoColor=white)

## 🌟 Welcome to My Django Journey - Episode 3

In this episode, I've built an enhanced To-Do List application with Django, focusing on clean code organization and core Django concepts. This application demonstrates fundamental CRUD operations while maintaining a simple yet effective user interface.

## 🚀 Features

- **Task Management**: Create, view, and delete tasks with a clean interface
- **Task Completion**: Toggle tasks between completed and not completed states
- **Simple UI**: Intuitive user interface with clear visual feedback
- **Responsive Design**: Works on both desktop and mobile devices
- **Database Backed**: All tasks are stored in a SQLite database

## 🛠 Technical Stack

- **Backend**: Django 4.2+
- **Frontend**: HTML5 with Django Template Language
- **Database**: SQLite (development)
- **Styling**: Minimalist approach with native HTML

## 📦 Installation

1. **Clone the repository**

   ```bash
   git clone https://github.com/yourusername/django-todo-ep3.git
   cd django-todo-ep3
   ```

2. **Set up a virtual environment** (recommended)

   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

4. **Run migrations**

   ```bash
   python manage.py migrate
   ```

5. **Run the development server**

   ```bash
   python manage.py runserver
   ```

6. **Access the application**
   - Task List: http://127.0.0.1:8000/
   - Add New Task: http://127.0.0.1:8000/tasks/create/

## 🎯 Key Learning Points

This episode focused on:

- **Model Design**: Created a clean `Task` model with essential fields
- **View Patterns**: Implemented function-based views for all CRUD operations
- **Template Structure**: Organized templates following Django conventions
- **URL Routing**: Set up clean and RESTful URL patterns
- **Form Handling**: Processed form submissions with proper validation
- **Database Operations**: Used Django ORM for efficient database interactions

## 🏗 Project Structure

```
django-todo-ep3/
├── config/                 # Project configuration
│   ├── __init__.py
│   ├── settings.py        # Django settings
│   ├── urls.py           # Main URL configuration
│   └── wsgi.py
├── todoapp/              # Main app directory
│   ├── migrations/       # Database migrations
│   ├── templates/        # HTML templates
│   │   └── todoapp/
│   │       ├── task_list.html  # List all tasks
│   │       └── task_form.html  # Form to create a new task
│   ├── __init__.py
│   ├── admin.py        # Admin configuration
│   ├── apps.py         # App configuration
│   ├── models.py       # Database models
│   ├── urls.py         # App URL configuration
│   └── views.py        # View functions
├── manage.py           # Django management script
└── db.sqlite3          # SQLite database (development)
```

## 📝 Usage

1. **View Tasks**: Navigate to the home page to see all your to-do items
2. **Add a Task**: Click "Add Task" and enter a title for your new task
3. **Toggle Completion**: Click "Toggle" to mark a task as complete or incomplete
4. **Delete a Task**: Click "Delete" to remove a task from your list

## 🌱 What's Next?

Potential enhancements for future episodes:

- [ ] Add user authentication
- [ ] Implement task categories
- [ ] Add due dates to tasks
- [ ] Include task descriptions
- [ ] Improve the UI with CSS/JavaScript
- [ ] Add task prioritization
- [ ] Implement task search functionality

## 🤝 Contributing

I'm always looking to improve and learn! If you find any issues or have suggestions, feel free to open an issue or submit a pull request.

## 📝 License

This project is open source and available under the [MIT License](LICENSE).

---

Built with ❤️ and Django by [Shemaiah Yaba-Shiaka]  
Connect with me on [Meet Shemaiah](https://meet-yabashiaka.vercel.app)
