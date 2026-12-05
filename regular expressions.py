import re
string = "User123 logged in at 10:45AM on 12-08-2025,Email:user.test_49@mail.com,Contact:+91-99765-43110"
login_time = re.findall(r"\d{2}:\d{2}[A-Z]+",string)
number = re.findall(r"\+\d{2}\-\d{5}\-\d{5}",string)
print(login_time)
print(number)