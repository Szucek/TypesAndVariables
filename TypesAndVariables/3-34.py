# A program that formats phone number
phone = input('Enter phone number: ')
formatted = f'{phone[:3]}-{phone[3:6]}-{phone[6:]}'
print(f'Phone number: {formatted}')