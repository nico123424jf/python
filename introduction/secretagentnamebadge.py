# part one : Ask the agent for their details
name = input("Enter your real name, Agent: ")
gadget = input("Enter your favourite gadget: ")
agent_number = 70952
speed_rating = 9.5
mission_count = 10
height=5.1
is_active = True

# part two : Store agent details after using different data types
print("Name:", name, "-> type", type(name))
print("Gadget:", gadget, "-> type", type(gadget))
print("Agent number:", agent_number , "-> type:", type(agent_number))
print("Speed Rating:", speed_rating , "-> type:", type(speed_rating))
print("Mission Count:", mission_count , "-> type:", type(mission_count))
print("Height :", height , "-> type:", type(height))
print("is_active:", is_active , "-> type:", type(is_active))

# typecast the numbers and true or false values into text

agent_number_text =str(agent_number)
mission_count_text = str(mission_count)
speed_rating_text = str(speed_rating)
height_text = str(height)
status_text = str(is_active)

print("Agent number:", agent_number_text , "-> type:", type(agent_number_text))
print("Mission Count:", mission_count_text , "-> type:", type(mission_count_text))
print("Speed Rating:", speed_rating_text , "-> type:", type(speed_rating_text))
print("Height :", height_text , "-> type:", type(height_text))
print("is_active:", status_text , "-> type:", type(status_text))

# slice name to make secret code name
first_three = name[0:3]
last_letters = name[-1:]
code_name = first_three + last_letters
print("first three letters of your name:", first_three)
print("last letters of your name:", last_letters)
print("your secret code name is:", code_name)

 # reverse gadget name using slicing
reversed_gadget = gadget[::-1]
print("Reversed gadget name:", reversed_gadget)

# join everything to make a final message

badge_line_1="AGENT"+code_name.upper()
badge_line_2="ID:" +agent_number_text + "| MISSIONS:" +mission_count_text
badge_line_3="SPEED:" +speed_rating_text + "| ACTIVE:" +status_text
badge_line_4="secret GADGET code:" +reversed_gadget.upper() 
print("===============================")
print(badge_line_1)
print(badge_line_2)
print(badge_line_3)
print(badge_line_4)
print("===============================")