# Using an infinite loop
def get_formatted_name(first_name, last_name, m_name):
    full_name = first_name + ' ' + m_name + ' ' + last_name
    return full_name.title()
while True:
    print("\nPlease tell me your name. ")
    print("(Enter 'q' to stop.) ")

    f_name = input("First name: ")
    if f_name == 'q':
        break
    l_name = input("Last name: ")
    if l_name == 'q':
        break
    m_name = input("Middle name: ")
    if m_name == 'q':
        break

    formatted_name = get_formatted_name(f_name, l_name, m_name)
    print("\nHello " + formatted_name + "!")
