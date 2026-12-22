def check_password(password):
  has_digit = any(c.isdigit() for c in password)
  if len(password) >=8 and has_digit:
    return "Strong enough"

  else:
    return "Too weak"

print(check_password('lama12345'))
print(check_password('lamalama')
print(check_password('abc'))
