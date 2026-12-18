import requests

# 1. ISS-ის მდებარეობის API-ის მისამართი
url = "https://api.wheretheiss.at/v1/satellites/25544"

# 2. HTTP GET მოთხოვნის გაგზავნა და პასუხის მიღება
response = requests.get(url)

# 3. JSON პასუხის გადაყვანა Python-ის ლექსიკონში
data = response.json()

# 4. განედისა და გრძედის ამოღება და ეკრანზე გამოტანა
lat = data["latitude"]
lon = data["longitude"]

print(f"ISS-ის მდებარეობა — განედი: {lat:.4f}, გრძედი: {lon:.4f}")a