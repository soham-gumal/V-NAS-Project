import os
from dotenv import load_dotenv
from netmiko import ConnectHandler
from netmiko.exceptions import NetmikoTimeoutException, NetmikoAuthenticationException

# Load environment variables from the .env file in the root directory
load_dotenv()

def execute_network_command(command_to_run):
    """
    Connects to the network device via SSH, executes the command,
    and returns the raw text output.
    """
    # Retrieve credentials securely from environment variables
    host_ip = os.getenv("ROUTER_IP")
    username = os.getenv("ROUTER_USER")
    password = os.getenv("ROUTER_PASS")
    secret = os.getenv("ROUTER_SECRET") 

    # Safety check to ensure the .env file is set up correctly
    if not all([host_ip, username, password]):
        return "Error: Missing network credentials. Please check your .env file."

    # Define the device dictionary for Netmiko (configured for Cisco IOS by default)
    device = {
        'device_type': 'cisco_ios',
        'host': host_ip,
        'username': username,
        'password': password,
        'secret': secret, 
        'timeout': 15 
    }

    try:
        # Establish the secure SSH connection
        with ConnectHandler(**device) as net_connect:
            # Enter privileged exec mode if a secret password was provided
            if secret:
                net_connect.enable()
            
            # Send the command and capture the router's terminal output
            output = net_connect.send_command(command_to_run)
            return output

    except NetmikoAuthenticationException:
        return f"Authentication failed: Check the username and password for {host_ip}."
    except NetmikoTimeoutException:
        return f"Connection timed out: The device at {host_ip} is unreachable."
    except Exception as e:
        return f"An unexpected network error occurred: {str(e)}"