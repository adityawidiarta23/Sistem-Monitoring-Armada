# ==============================================================================
# DATA IN-MEMORY (Pengganti Database)
# ==============================================================================
vehicles = [
    {
        "id": 1,
        "plate": "B 4120 KXZ",
        "model": "ALVA Cervo EV",
        "type": "EV",
        "odometer": 4820.0,
        "location": "Galaxy Bekasi",
        "rules": [
            {
                "component": "Kampas Rem",
                "interval": 5000.0,
                "last_service": 0.0,
            },
            {
                "component": "V-Belt & Baterai",
                "interval": 10000.0,
                "last_service": 0.0,
            },
        ],
    },
    {
        "id": 2,
        "plate": "B 9012 TGH",
        "model": "Daihatsu GranMax",
        "type": "BBM",
        "odometer": 29950.0,
        "location": "Cilodong Depok",
        "rules": [
            {
                "component": "Ganti Oli & Filter",
                "interval": 10000.0,
                "last_service": 19800.0,
            },
            {
                "component": "Tune Up & Rem",
                "interval": 15000.0,
                "last_service": 20000.0,
            },
        ],
    },
]

trip_logs = []

