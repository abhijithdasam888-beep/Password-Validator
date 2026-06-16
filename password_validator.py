
#checks if the password has atleast one uppercase and one lowercase.

Example_password = 'Password123'  # Sample password.


# function to check the password .
# decides if password is valid.
def password_validator(password):

    has_upper = any(alpha.isupper() for alpha in password)
    has_lower = any(alpha.islower() for alpha in password)

    return has_upper and has_lower


# calling the function.
print(password_validator(Example_password)) # Prints true