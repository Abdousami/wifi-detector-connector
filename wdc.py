import pywifi
import time
from pywifi import const

def scan():
    interface = pywifi.PyWifi().interface()[0]
    interface.scan()
    time.sleep(3)
    for result in interface.scan_results():
        print(f"ssid :{result.ssid}")
        print(f"bssid :{result.bssid}")
        print(f"auth :{result.auth}")
        print(f"signal :{result.signal}")
        print(f"akm :{result.akm}")
        print(f"cipher :{result.cipher}")


def connect(ssid , auth , key , akm , cipher):
    interface = pywifi.PyWifi().interface()[0]
    profile = pywifi.Profile()
    profile.ssid = ssid
    profile.auth = auth
    profile.key=key
    profile.akm.append(akm)
    profile.cipher=cipher
    
    tmp_profile = interface.add_network_profile(profile)
    interface.connect(tmp_profile)
    time.sleep(8)
    if interface.status() == const.IFACE_CONNECTED:
        print("Connected successfully")
    else:
        print("Failed to connect")

scan()
connect("name",const.AUTH_ALG_OPEN,"password",const.AKM_TYPE_WPA2PSK,const.CIPHER_TYPE_CCMP)