# main.py
import app  # This imports your app.py file

# Use the 'client' object from app.py
# This will get your OWN user info
response = app.client.get_me()

# Print the data from the response
print(response.data)