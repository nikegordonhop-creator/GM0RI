#!/usr/bin/env python3

import socket
import whois
import requests
import dns.resolver
import sys
import os
import json
from colorama import Fore, Style, init
from datetime import datetime
import google.generativeai as genai
from geopy.geocoders import Nominatim

# Initialize colorama
init(autoreset=True)

class GM0RI:
    def __init__(self):
        self.banner = f"""
{Fore.CYAN}
 ██████╗ ███╗   ███╗ ██████╗ ██████╗ ██╗
██╔════╝ ████╗ ████║██╔═████╗██╔══██╗██║
██║  ███╗██╔████╔██║██║██╔██║██████╔╝██║
██║   ██║██║╚██╔╝██║████╔╝██║██╔══██╗██║
╚██████╔╝██║ ╚═╝ ██║╚██████╔╝██║  ██║██║
 ╚═════╝ ╚═╝     ╚═╝ ╚═════╝ ╚═╝  ╚═╝╚═╝
{Style.RESET_ALL}
{Fore.YELLOW}[+] GM0RI OSINT Framework v2.0 - AI Enhanced{Style.RESET_ALL}
{Fore.GREEN}[+] Advanced Information Gathering Tool{Style.RESET_ALL}
{Fore.RED}[!] Use Responsibly - Educational Purposes Only{Style.RESET_ALL}
"""
        # API KEY EMBEDDED - AI ENABLED BY DEFAULT
        self.api_key = "AIzaSyAQejBPgaL2jRrsoraOihWFVhDKmYgN_As"
        self.ai_enabled = True
        
        try:
            genai.configure(api_key=self.api_key)
            # Test with the correct model
            model = genai.GenerativeModel('gemini-1.5-flash')
            print(f"{Fore.GREEN}[✓] AI System Initialized{Style.RESET_ALL}")
        except Exception as e:
            print(f"{Fore.RED}[!] AI Initialization Warning: {str(e)}{Style.RESET_ALL}")
            self.ai_enabled = False
    
    def ai_analyze_results(self, data, domain):
        """Use AI to analyze OSINT results"""
        if not self.ai_enabled:
            print(f"{Fore.RED}[!] AI not available{Style.RESET_ALL}")
            return
        
        print(f"\n{Fore.GREEN}[*] AI Analysis in progress...{Style.RESET_ALL}")
        print(f"{Fore.CYAN}{'='*60}{Style.RESET_ALL}")
        
        try:
            model = genai.GenerativeModel('gemini-1.5-flash')
            
            prompt = f"""
            As a cybersecurity expert, analyze this OSINT data for domain: {domain}
            
            Data collected:
            {data}
            
            Provide:
            1. Security assessment of the infrastructure
            2. Potential vulnerabilities or misconfigurations
            3. Recommendations for the domain owner
            4. Any suspicious patterns or findings
            5. Summary of the digital footprint
            
            Be concise and professional.
            """
            
            response = model.generate_content(prompt)
            
            print(f"\n{Fore.YELLOW}[+] AI Security Analysis:{Style.RESET_ALL}\n")
            print(f"{Fore.GREEN}{response.text}{Style.RESET_ALL}")
            
        except Exception as e:
            print(f"{Fore.RED}[✗] AI Analysis Error: {str(e)}{Style.RESET_ALL}")
    
    def print_banner(self):
        os.system('clear')
        print(self.banner)
        if self.ai_enabled:
            print(f"{Fore.GREEN}[✓] AI: Enabled & Ready{Style.RESET_ALL}")
        else:
            print(f"{Fore.RED}[✗] AI: Disabled{Style.RESET_ALL}")
    
    def print_menu(self):
        print(f"\n{Fore.CYAN}{'='*60}{Style.RESET_ALL}")
        print(f"{Fore.YELLOW}[1]{Style.RESET_ALL} IP Address Collection from Domain")
        print(f"{Fore.YELLOW}[2]{Style.RESET_ALL} WHOIS Domain Information")
        print(f"{Fore.YELLOW}[3]{Style.RESET_ALL} Deep IP Address Collector")
        print(f"{Fore.YELLOW}[4]{Style.RESET_ALL} Full Scan (All Modules)")
        print(f"{Fore.YELLOW}[5]{Style.RESET_ALL} IP Geolocation & Physical Address Lookup")
        print(f"{Fore.YELLOW}[6]{Style.RESET_ALL} AI Analysis of Last Scan")
        print(f"{Fore.YELLOW}[0]{Style.RESET_ALL} Exit")
        print(f"{Fore.CYAN}{'='*60}{Style.RESET_ALL}\n")
    
    def get_ip_from_domain(self, domain):
        """Module 1: Collect IP addresses from domain"""
        print(f"\n{Fore.GREEN}[*] Starting IP Collection for: {domain}{Style.RESET_ALL}")
        print(f"{Fore.CYAN}{'='*60}{Style.RESET_ALL}")
        
        results = f"\n=== IP COLLECTION FOR {domain} ===\n"
        
        try:
            # Get A records
            print(f"\n{Fore.YELLOW}[+] Resolving A Records...{Style.RESET_ALL}")
            ip_address = socket.gethostbyname(domain)
            print(f"{Fore.GREEN}[✓] Primary IP: {ip_address}{Style.RESET_ALL}")
            results += f"Primary IP: {ip_address}\n"
            
            # Get all A records
            try:
                resolver = dns.resolver.Resolver()
                a_records = resolver.resolve(domain, 'A')
                print(f"\n{Fore.YELLOW}[+] All A Records:{Style.RESET_ALL}")
                results += "\nA Records:\n"
                for ip in a_records:
                    print(f"{Fore.GREEN}    [→] {ip}{Style.RESET_ALL}")
                    results += f"  - {ip}\n"
            except Exception as e:
                print(f"{Fore.RED}[!] Could not fetch multiple A records{Style.RESET_ALL}")
            
            # Get IPv6 if available
            try:
                aaaa_records = resolver.resolve(domain, 'AAAA')
                print(f"\n{Fore.YELLOW}[+] IPv6 Addresses (AAAA Records):{Style.RESET_ALL}")
                results += "\nIPv6 Addresses:\n"
                for ip in aaaa_records:
                    print(f"{Fore.GREEN}    [→] {ip}{Style.RESET_ALL}")
                    results += f"  - {ip}\n"
            except:
                print(f"\n{Fore.YELLOW}[!] No IPv6 addresses found{Style.RESET_ALL}")
            
            # Get MX records
            try:
                mx_records = resolver.resolve(domain, 'MX')
                print(f"\n{Fore.YELLOW}[+] Mail Servers (MX Records):{Style.RESET_ALL}")
                results += "\nMail Servers:\n"
                for mx in mx_records:
                    print(f"{Fore.GREEN}    [→] {mx.exchange} (Priority: {mx.preference}){Style.RESET_ALL}")
                    results += f"  - {mx.exchange} (Priority: {mx.preference})\n"
            except:
                print(f"\n{Fore.YELLOW}[!] No MX records found{Style.RESET_ALL}")
            
            # Get NS records
            try:
                ns_records = resolver.resolve(domain, 'NS')
                print(f"\n{Fore.YELLOW}[+] Name Servers (NS Records):{Style.RESET_ALL}")
                results += "\nName Servers:\n"
                for ns in ns_records:
                    print(f"{Fore.GREEN}    [→] {ns}{Style.RESET_ALL}")
                    results += f"  - {ns}\n"
            except:
                print(f"\n{Fore.YELLOW}[!] No NS records found{Style.RESET_ALL}")
            
            self.last_results = results
            return results
            
        except socket.gaierror:
            print(f"{Fore.RED}[✗] Error: Could not resolve domain{Style.RESET_ALL}")
            return None
        except Exception as e:
            print(f"{Fore.RED}[✗] Error: {str(e)}{Style.RESET_ALL}")
            return None
    
    def get_whois_info(self, domain):
        """Module 2: Get WHOIS information"""
        print(f"\n{Fore.GREEN}[*] Fetching WHOIS Information for: {domain}{Style.RESET_ALL}")
        print(f"{Fore.CYAN}{'='*60}{Style.RESET_ALL}")
        
        results = f"\n=== WHOIS INFORMATION FOR {domain} ===\n"
        
        try:
            w = whois.whois(domain)
            
            print(f"\n{Fore.YELLOW}[+] Domain Information:{Style.RESET_ALL}")
            print(f"{Fore.GREEN}    Domain Name: {w.domain_name}{Style.RESET_ALL}")
            print(f"{Fore.GREEN}    Registrar: {w.registrar}{Style.RESET_ALL}")
            print(f"{Fore.GREEN}    Creation Date: {w.creation_date}{Style.RESET_ALL}")
            print(f"{Fore.GREEN}    Expiration Date: {w.expiration_date}{Style.RESET_ALL}")
            print(f"{Fore.GREEN}    Updated Date: {w.updated_date}{Style.RESET_ALL}")
            
            results += f"Domain Name: {w.domain_name}\n"
            results += f"Registrar: {w.registrar}\n"
            results += f"Creation Date: {w.creation_date}\n"
            results += f"Expiration Date: {w.expiration_date}\n"
            results += f"Updated Date: {w.updated_date}\n"
            
            if w.name_servers:
                print(f"\n{Fore.YELLOW}[+] Name Servers:{Style.RESET_ALL}")
                results += "\nName Servers:\n"
                for ns in w.name_servers:
                    print(f"{Fore.GREEN}    [→] {ns}{Style.RESET_ALL}")
                    results += f"  - {ns}\n"
            
            if w.emails:
                print(f"\n{Fore.YELLOW}[+] Contact Emails:{Style.RESET_ALL}")
                results += "\nContact Emails:\n"
                for email in w.emails:
                    print(f"{Fore.GREEN}    [→] {email}{Style.RESET_ALL}")
                    results += f"  - {email}\n"
            
            print(f"\n{Fore.YELLOW}[+] Organization: {w.org}{Style.RESET_ALL}")
            print(f"{Fore.YELLOW}[+] Country: {w.country}{Style.RESET_ALL}")
            
            results += f"\nOrganization: {w.org}\n"
            results += f"Country: {w.country}\n"
            
            self.last_results = results
            return results
            
        except Exception as e:
            print(f"{Fore.RED}[✗] Error fetching WHOIS: {str(e)}{Style.RESET_ALL}")
            return None
    
    def deep_ip_collector(self, domain):
        """Module 3: Deep IP collection with subdomain enumeration"""
        print(f"\n{Fore.GREEN}[*] Deep IP Collection for: {domain}{Style.RESET_ALL}")
        print(f"{Fore.CYAN}{'='*60}{Style.RESET_ALL}")
        
        results = f"\n=== DEEP IP COLLECTION FOR {domain} ===\n"
        
        # Common subdomains to check
        subdomains = [
            'www', 'mail', 'ftp', 'smtp', 'pop', 'ns1', 'ns2', 
            'webmail', 'admin', 'blog', 'dev', 'staging', 'api',
            'test', 'portal', 'vpn', 'remote', 'shop', 'store',
            'cpanel', 'webdisk', 'ns3', 'ns4', 'autodiscover'
        ]
        
        found_ips = set()
        found_hosts = []
        
        print(f"\n{Fore.YELLOW}[+] Scanning common subdomains...{Style.RESET_ALL}")
        results += "\nSubdomain Scan Results:\n"
        
        for sub in subdomains:
            full_domain = f"{sub}.{domain}"
            try:
                ip = socket.gethostbyname(full_domain)
                if ip not in found_ips:
                    found_ips.add(ip)
                    found_hosts.append((full_domain, ip))
                    print(f"{Fore.GREEN}[✓] Found: {full_domain} → {ip}{Style.RESET_ALL}")
                    results += f"  {full_domain} → {ip}\n"
            except:
                pass
        
        # Get geolocation info for unique IPs
        print(f"\n{Fore.YELLOW}[+] IP Geolocation Information:{Style.RESET_ALL}")
        results += "\nGeolocation Data:\n"
        for ip in found_ips:
            try:
                response = requests.get(f"http://ip-api.com/json/{ip}", timeout=5)
                if response.status_code == 200:
                    data = response.json()
                    print(f"\n{Fore.CYAN}IP: {ip}{Style.RESET_ALL}")
                    print(f"{Fore.GREEN}    Country: {data.get('country', 'N/A')}{Style.RESET_ALL}")
                    print(f"{Fore.GREEN}    Region: {data.get('regionName', 'N/A')}{Style.RESET_ALL}")
                    print(f"{Fore.GREEN}    City: {data.get('city', 'N/A')}{Style.RESET_ALL}")
                    print(f"{Fore.GREEN}    ISP: {data.get('isp', 'N/A')}{Style.RESET_ALL}")
                    print(f"{Fore.GREEN}    Organization: {data.get('org', 'N/A')}{Style.RESET_ALL}")
                    
                    results += f"\nIP: {ip}\n"
                    results += f"  Country: {data.get('country', 'N/A')}\n"
                    results += f"  Region: {data.get('regionName', 'N/A')}\n"
                    results += f"  City: {data.get('city', 'N/A')}\n"
                    results += f"  ISP: {data.get('isp', 'N/A')}\n"
                    results += f"  Organization: {data.get('org', 'N/A')}\n"
            except:
                pass
        
        print(f"\n{Fore.YELLOW}[+] Total unique IPs found: {len(found_ips)}{Style.RESET_ALL}")
        results += f"\nTotal unique IPs: {len(found_ips)}\n"
        
        self.last_results = results
        return results
    
    def ip_geolocation_lookup(self):
        """Module 5: Dedicated IP Geolocation with Physical Address"""
        print(f"\n{Fore.GREEN}[*] IP Geolocation & Physical Address Lookup{Style.RESET_ALL}")
        print(f"{Fore.CYAN}{'='*60}{Style.RESET_ALL}")
        
        ip_input = input(f"\n{Fore.YELLOW}[?] Enter IP address or domain: {Style.RESET_ALL}").strip()
        
        if not ip_input:
            print(f"{Fore.RED}[!] Input cannot be empty{Style.RESET_ALL}")
            return
        
        # Check if input is domain or IP
        try:
            # Try to resolve if it's a domain
            ip = socket.gethostbyname(ip_input)
            print(f"{Fore.GREEN}[✓] Resolved {ip_input} to {ip}{Style.RESET_ALL}")
        except:
            # It's already an IP
            ip = ip_input
        
        print(f"\n{Fore.YELLOW}[+] Gathering detailed geolocation data...{Style.RESET_ALL}")
        print(f"{Fore.CYAN}{'='*60}{Style.RESET_ALL}")
        
        try:
            # Get data from ip-api.com (free, detailed)
            response = requests.get(f"http://ip-api.com/json/{ip}?fields=66846719", timeout=10)
            
            if response.status_code == 200:
                data = response.json()
                
                if data.get('status') == 'success':
                    print(f"\n{Fore.CYAN}╔══════════════════════════════════════════════════════════╗{Style.RESET_ALL}")
                    print(f"{Fore.CYAN}║        GEOLOCATION REPORT FOR: {ip:<26}║{Style.RESET_ALL}")
                    print(f"{Fore.CYAN}╚══════════════════════════════════════════════════════════╝{Style.RESET_ALL}")
                    
                    print(f"\n{Fore.YELLOW}[+] Location Information:{Style.RESET_ALL}")
                    print(f"{Fore.GREEN}    Country: {data.get('country', 'N/A')} ({data.get('countryCode', 'N/A')}){Style.RESET_ALL}")
                    print(f"{Fore.GREEN}    Region: {data.get('regionName', 'N/A')} ({data.get('region', 'N/A')}){Style.RESET_ALL}")
                    print(f"{Fore.GREEN}    City: {data.get('city', 'N/A')}{Style.RESET_ALL}")
                    print(f"{Fore.GREEN}    ZIP Code: {data.get('zip', 'N/A')}{Style.RESET_ALL}")
                    print(f"{Fore.GREEN}    Timezone: {data.get('timezone', 'N/A')}{Style.RESET_ALL}")
                    
                    print(f"\n{Fore.YELLOW}[+] Coordinates:{Style.RESET_ALL}")
                    lat = data.get('lat', 'N/A')
                    lon = data.get('lon', 'N/A')
                    print(f"{Fore.GREEN}    Latitude: {lat}{Style.RESET_ALL}")
                    print(f"{Fore.GREEN}    Longitude: {lon}{Style.RESET_ALL}")
                    
                    if lat != 'N/A' and lon != 'N/A':
                        google_maps = f"https://www.google.com/maps?q={lat},{lon}"
                        print(f"{Fore.CYAN}    Google Maps: {google_maps}{Style.RESET_ALL}")
                    
                    print(f"\n{Fore.YELLOW}[+] Network Information:{Style.RESET_ALL}")
                    print(f"{Fore.GREEN}    ISP: {data.get('isp', 'N/A')}{Style.RESET_ALL}")
                    print(f"{Fore.GREEN}    Organization: {data.get('org', 'N/A')}{Style.RESET_ALL}")
                    print(f"{Fore.GREEN}    AS: {data.get('as', 'N/A')}{Style.RESET_ALL}")
                    
                    # Try to get reverse geocoded address
                    if lat != 'N/A' and lon != 'N/A':
                        print(f"\n{Fore.YELLOW}[+] Attempting to get physical address...{Style.RESET_ALL}")
                        try:
                            geolocator = Nominatim(user_agent="GM0RI_OSINT_Tool")
                            location = geolocator.reverse(f"{lat}, {lon}", language='en')
                            
                            if location:
                                print(f"{Fore.GREEN}[✓] Physical Address:{Style.RESET_ALL}")
                                print(f"{Fore.CYAN}    {location.address}{Style.RESET_ALL}")
                                
                                # Parse detailed address components
                                if hasattr(location, 'raw') and 'address' in location.raw:
                                    addr = location.raw['address']
                                    print(f"\n{Fore.YELLOW}[+] Address Components:{Style.RESET_ALL}")
                                    
                                    address_fields = [
                                        ('road', 'Street'),
                                        ('house_number', 'House Number'),
                                        ('suburb', 'Suburb'),
                                        ('city', 'City'),
                                        ('state', 'State'),
                                        ('postcode', 'Postal Code'),
                                        ('country', 'Country')
                                    ]
                                    
                                    for field, label in address_fields:
                                        if field in addr:
                                            print(f"{Fore.GREEN}    {label}: {addr[field]}{Style.RESET_ALL}")
                        except Exception as e:
                            print(f"{Fore.YELLOW}[!] Could not retrieve detailed address: {str(e)}{Style.RESET_ALL}")
                    
                    # Additional security info
                    print(f"\n{Fore.YELLOW}[+] Security Information:{Style.RESET_ALL}")
                    print(f"{Fore.GREEN}    Proxy: {data.get('proxy', False)}{Style.RESET_ALL}")
                    print(f"{Fore.GREEN}    Hosting: {data.get('hosting', False)}{Style.RESET_ALL}")
                    
                    # Try ipinfo.io for additional data
                    print(f"\n{Fore.YELLOW}[+] Cross-referencing with additional sources...{Style.RESET_ALL}")
                    try:
                        ipinfo = requests.get(f"https://ipinfo.io/{ip}/json", timeout=5)
                        if ipinfo.status_code == 200:
                            ipdata = ipinfo.json()
                            print(f"{Fore.GREEN}    Company: {ipdata.get('org', 'N/A')}{Style.RESET_ALL}")
                            print(f"{Fore.GREEN}    Postal: {ipdata.get('postal', 'N/A')}{Style.RESET_ALL}")
                    except:
                        pass
                    
                else:
                    print(f"{Fore.RED}[✗] IP lookup failed: {data.get('message', 'Unknown error')}{Style.RESET_ALL}")
            else:
                print(f"{Fore.RED}[✗] Failed to connect to geolocation service{Style.RESET_ALL}")
                
        except Exception as e:
            print(f"{Fore.RED}[✗] Error: {str(e)}{Style.RESET_ALL}")
    
    def full_scan(self, domain):
        """Run all modules"""
        print(f"\n{Fore.GREEN}[*] Running Full Scan on: {domain}{Style.RESET_ALL}")
        
        all_results = f"FULL SCAN REPORT FOR: {domain}\n"
        all_results += f"Timestamp: {datetime.now()}\n"
        all_results += "="*60 + "\n"
        
        result1 = self.get_ip_from_domain(domain)
        if result1:
            all_results += result1
        
        input(f"\n{Fore.CYAN}Press Enter to continue...{Style.RESET_ALL}")
        
        result2 = self.get_whois_info(domain)
        if result2:
            all_results += result2
        
        input(f"\n{Fore.CYAN}Press Enter to continue...{Style.RESET_ALL}")
        
        result3 = self.deep_ip_collector(domain)
        if result3:
            all_results += result3
        
        self.last_results = all_results
        
        # Ask if user wants AI analysis
        if self.ai_enabled:
            ai_choice = input(f"\n{Fore.YELLOW}[?] Run AI analysis on results? (y/n): {Style.RESET_ALL}").strip().lower()
            if ai_choice == 'y':
                self.ai_analyze_results(all_results, domain)
        
        # Save results
        save_choice = input(f"\n{Fore.YELLOW}[?] Save results to file? (y/n): {Style.RESET_ALL}").strip().lower()
        if save_choice == 'y':
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"gm0ri_{domain}_{timestamp}.txt"
            with open(filename, 'w') as f:
                f.write(all_results)
            print(f"{Fore.GREEN}[✓] Results saved to: {filename}{Style.RESET_ALL}")
    
    def run(self):
        """Main program loop"""
        self.last_results = None
        
        while True:
            self.print_banner()
            self.print_menu()
            
            try:
                choice = input(f"{Fore.YELLOW}GM0RI > {Style.RESET_ALL}").strip()
                
                if choice == '0':
                    print(f"\n{Fore.GREEN}[+] Thanks for using GM0RI!{Style.RESET_ALL}")
                    sys.exit(0)
                
                elif choice == '6':
                    if self.last_results:
                        domain = input(f"\n{Fore.YELLOW}[?] Enter domain name for this analysis: {Style.RESET_ALL}").strip()
                        self.ai_analyze_results(self.last_results, domain)
                    else:
                        print(f"{Fore.RED}[!] No scan results available. Run a scan first.{Style.RESET_ALL}")
                    input(f"\n{Fore.CYAN}Press Enter to continue...{Style.RESET_ALL}")
                
                elif choice == '5':
                    self.ip_geolocation_lookup()
                    input(f"\n{Fore.CYAN}Press Enter to continue...{Style.RESET_ALL}")
                
                elif choice in ['1', '2', '3', '4']:
                    domain = input(f"\n{Fore.YELLOW}[?] Enter domain (e.g., example.com): {Style.RESET_ALL}").strip()
                    
                    if not domain:
                        print(f"{Fore.RED}[!] Domain cannot be empty{Style.RESET_ALL}")
                        input(f"\n{Fore.CYAN}Press Enter to continue...{Style.RESET_ALL}")
                        continue
                    
                    # Remove http:// or https:// if present
                    domain = domain.replace('http://', '').replace('https://', '').split('/')[0]
                    
                    if choice == '1':
                        self.get_ip_from_domain(domain)
                    elif choice == '2':
                        self.get_whois_info(domain)
                    elif choice == '3':
                        self.deep_ip_collector(domain)
                    elif choice == '4':
                        self.full_scan(domain)
                    
                    input(f"\n{Fore.CYAN}Press Enter to continue...{Style.RESET_ALL}")
                
                else:
                    print(f"{Fore.RED}[!] Invalid option{Style.RESET_ALL}")
                    input(f"\n{Fore.CYAN}Press Enter to continue...{Style.RESET_ALL}")
            
            except KeyboardInterrupt:
                print(f"\n\n{Fore.GREEN}[+] Thanks for using GM0RI!{Style.RESET_ALL}")
                sys.exit(0)
            except Exception as e:
                print(f"{Fore.RED}[!] Error: {str(e)}{Style.RESET_ALL}")
                input(f"\n{Fore.CYAN}Press Enter to continue...{Style.RESET_ALL}")

if __name__ == "__main__":
    tool = GM0RI()
    tool.run()
