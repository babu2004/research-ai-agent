from agent import run_agent
print("\n=== Autonomous Research AI Assistant ===\n")
print("Type 'exit' to quit.\n")





# MAIN LOOP


while True:

    user_input = input("You: ")

    if user_input.lower() == "exit":

        break

    response = run_agent(user_input)

    print("\nAgent:\n")
    print(response)




    # =========================
    # CALCULATOR TOOL
    # =========================

 
        
    # =========================
    # TIME TOOL
    # =========================




    # =========================
    # WEATHER TOOL
    # =========================





    #========================
    # HISTORY TOOL
    #========================


    # =========================
    # RESEARCH TOOL
    # =========================        



    # =========================
    # NORMAL CHAT
    # =========================

