# Personal Blog Project

This is a dynamic personal blog project built with Django for the backend and HTML, CSS, and JavaScript for the frontend. The project includes various features to enhance user experience and content management.

## Features

- **Home Page**: A welcoming home page that displays featured blog posts and an introduction.
- **Blog Posts**: Create, read, update, and delete blog posts with rich content.
- **User Authentication**: Secure user login, signup, and profile management.
- **Admin Panel**: Manage blog content, users, and comments through the Django admin interface.
- **Contact Form**: A form for users to reach out with inquiries or feedback.
- **Comments**: Users can leave comments on blog posts to engage with the content.
- **Tags/Categories**: Organize blog posts with tags and categories for easier navigation.
- **Responsive Design**: The site is designed to be mobile-friendly and accessible on various devices.
- **Privacy Policy & Terms of Service**: Clear documentation regarding user data and site usage.
- **Social Media Links**: Connect with users through various social media platforms.
- **Search Bar**: A search functionality to help users find specific content easily.

## Installation

1. Clone the repository:
   ```
   git clone <repository-url>
   cd personal-blog
   ```

2. Create a virtual environment:
   ```
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```

3. Install the required packages:
   ```
   pip install -r requirements.txt
   ```

4. Set up the environment variables:
   Copy `.env.example` to `.env` and fill in the necessary configurations.

5. Run migrations:
   ```
   python manage.py migrate
   ```

6. Create a superuser for the admin panel:
   ```
   python manage.py createsuperuser
   ```

7. Start the development server:
   ```
   python manage.py runserver
   ```

## Usage

- Access the home page at `http://127.0.0.1:8000/`.
- Log in to the admin panel at `http://127.0.0.1:8000/admin/` to manage content.
- Use the contact form to send messages.
- Explore blog posts, leave comments, and engage with the content.

## License

This project is licensed under the MIT License. See the LICENSE file for more details.

## Acknowledgments

- Django for the powerful web framework.
- Bootstrap for responsive design components.
- Font Awesome for social media icons.

Feel free to contribute to this project by submitting issues or pull requests!