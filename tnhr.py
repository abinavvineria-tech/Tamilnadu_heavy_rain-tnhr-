# A list of all 38 districts in Tamil Nadu with their English and Tamil names.
# There are 38 districts in total.
all_districts = [
    ("Ariyalur", "அரியலூர்"),
    ("Chengalpattu", "செங்கல்பட்டு"),
    ("Chennai", "சென்னை"),
    ("Coimbatore", "கோயம்புத்தூர்"),
    ("Cuddalore", "கடலூர்"),
    ("Dharmapuri", "தருமபுரி"),
    ("Dindigul", "திண்டுக்கல்"),
    ("Erode", "ஈரோடு"),
    ("Kallakurichi", "கள்ளக்குறிச்சி"),
    ("Kanchipuram", "காஞ்சிபுரம்"),
    ("Kanyakumari", "கன்னியாகுமரி"),
    ("Karur", "கரூர்"),
    ("Krishnagiri", "கிருஷ்ணகிரி"),
    ("Madurai", "மதுரை"),
    ("Mayiladuthurai", "மயிலாடுதுறை"),
    ("Nagapattinam", "நாகப்பட்டினம்"),
    ("Namakkal", "நாமக்கல்"),
    ("Nilgiris", "நீலகிரி"),
    ("Perambalur", "பெரம்பலூர்"),
    ("Pudukkottai", "புதுக்கோட்டை"),
    ("Ramanathapuram", "ராமநாதபுரம்"),
    ("Ranipet", "ராணிப்பேட்டை"),
    ("Salem", "சேலம்"),
    ("Sivagangai", "சிவகங்கை"),
    ("Tenkasi", "தென்காசி"),
    ("Thanjavur", "தஞ்சாவூர்"),
    ("Theni", "தேனி"),
    ("Thoothukudi", "தூத்துக்குடி"),
    ("Tiruchirappalli", "திருச்சிராப்பள்ளி"),
    ("Tirunelveli", "திருநெல்வேலி"),
    ("Tirupattur", "திருப்பத்தூர்"),
    ("Tiruppur", "திருப்பூர்"),
    ("Tiruvallur", "திருவள்ளூர்"),
    ("Tiruvannamalai", "திருவண்ணாமலை"),
    ("Tiruvarur", "திருவாரூர்"),
    ("Vellore", "வேலூர்"),
    ("Viluppuram", "விழுப்புரம்"),
    ("Virudhunagar", "விருதுநகர்")
]

# A list of districts with recent heavy rain reports as of October 2025.
districts_with_heavy_rain = [
    ("Ariyalur", "அரியலூர்"),
    ("Chennai", "சென்னை"),
    ("Cuddalore", "கடலூர்"),
    ("Kallakurichi", "கள்ளக்குறிச்சி"),
    ("Kanchipuram", "காஞ்சிபுரம்"),
    ("Kanyakumari", "கன்னியாகுமரி"),
    ("Mayiladuthurai", "மயிலாடுதுறை"),
    ("Nagapattinam", "நாகப்பட்டினம்"),
    ("Perambalur", "பெரம்பலூர்"),
    ("Pudukkottai", "புதுக்கோட்டை"),
    ("Ramanathapuram", "ராமநாதபுரம்"),
    ("Ranipet", "ராணிப்பேட்டை"),
    ("Thanjavur", "தஞ்சாவூர்"),
    ("Tirunelveli", "திருநெல்வேலி"),
    ("Tiruvallur", "திருவள்ளூர்"),
    ("Tiruvannamalai", "திருவண்ணாமலை"),
    ("Viluppuram", "விழுப்புரம்")
]

# Print all district names
print("--- All Districts of Tamil Nadu (தமிழ்நாட்டின் மாவட்டங்கள்) ---")
for english_name, tamil_name in all_districts:
    print(f"{english_name} - {tamil_name}")

# Print names of districts with heavy rain
print("\
--- Districts with Heavy Rain (கனமழை உள்ள மாவட்டங்கள்) ---")
for english_name, tamil_name in districts_with_heavy_rain:
    print(f"{english_name} - {tamil_name}")
