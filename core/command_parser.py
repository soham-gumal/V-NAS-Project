import re

def get_cisco_command(voice_input):
    """
    Analyzes the English voice input and translates it into a Cisco IOS command.
    Returns a tuple: (cli_command, voice_response)
    """
    text = voice_input.lower()

    # 1. Check Interface Status
    if "status" in text or "interfaces" in text:
        return "show ip interface brief", "Checking interface status."

    # 2. Check Routing Table
    elif "routing table" in text or "routes" in text:
        return "show ip route", "Pulling the routing table."

    # 3. CPU & Memory Health
    elif "cpu" in text or "health" in text:
        return "show processes cpu", "Checking router CPU utilization."

    # 4. Security / Access Lists
    elif "block" in text or "security" in text or "firewall" in text:
        # For the MVP, we will pull the ACL list. 
        # (Writing live config via voice requires a slightly different Netmiko function).
        return "show access-lists", "Security module activated. Displaying current access lists."

    # 5. Unknown Command
    else:
        return None, f"I did not understand the network command: {text}"