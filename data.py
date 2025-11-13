import random
import string


test_email = ''.join(random.choices(string.ascii_lowercase + string.digits,k=random.randint(5,10))) +'@gmail.com'
test_wrong_email = ''.join(random.choices(string.ascii_lowercase + string.digits,k=random.randint(5,10)))
test_password = ''.join(random.choices(string.ascii_lowercase + string.ascii_uppercase + string.digits, k = random.randint(5,10)))
test_existing_email = 'test_email1234567@gmail.com'
test_existing_email_password = '1234567'
test_random_listing_name = ''.join(random.choices(string.ascii_lowercase + string.digits,k=random.randint(10,25)))
test_random_price = str(random.randint(1,1000000000))