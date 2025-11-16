intraday-trading-app/
│
├── backend/                   # Django backend
│   ├── trading_app/           # Django project folder
│   ├── intraday/              # Django app with trading logic
│   │   ├── algorithms.py      # AI and trading algorithms
│   │   ├── models.py          # DB models for stocks and signals
│   │   ├── views.py           # API views
│   │   ├── serializers.py     # Django Rest Framework serializers
│   │   ├── urls.py            # API URL routing
│   │   └── tests.py
│   ├── manage.py              # Django management
│   └── requirements.txt       # Python package dependencies
│
├── frontend/                  # React frontend
│   ├── public/
│   ├── src/
│   │   ├── App.js             # Main React app
│   │   ├── components/        # React components (TradeSignalDisplay, etc.)
│   │   ├── api.js             # API helper file
│   │   └── index.js
│   ├── package.json
│   └── README.md
│
└── README.md                  # Project overview and setup instructions


C:\Users\kushs\intraday-trading-app\backend\intraday