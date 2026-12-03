import nmap

scanner = nmap.PortScanner()
ip = input("Agrega una IP o rango de tu red: ").strip()

print("Vas a revisar:", ip)
scanner.scan(hosts=ip, arguments="-sn")  #
print("Equipos encontrados:", scanner.all_hosts())