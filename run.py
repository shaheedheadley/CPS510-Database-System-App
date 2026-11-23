from app.app import create_app

# Initializes a flask app using create_app function in app/app.py
app = create_app()

# Main entry point of program; runs flask app defined above
if __name__ == '__main__':
    app.run(debug=True)