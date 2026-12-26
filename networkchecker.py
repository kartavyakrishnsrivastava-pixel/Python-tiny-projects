import ipaddress
ip_list = ["192.168.1.1", 
           "192.168.1.2", 
           "192.168.1.3", 
           "192.168.1.4", 
           "8.8.8.8"]



for ip in ip_list:
    address = ipaddress.ip_address(ip.strip())
    if address.is_private:
        print(f"{ip.strip()} is a private IP address.")
    else :
        print(f"{ip.strip()} is a public IP address.")
        
