# Real Estate Land Development ERP

A comprehensive Enterprise Resource Planning (ERP) system for Indian real estate builders to manage land development projects with automatic legal and financial calculations.

## 🏗️ System Overview

This ERP system is built specifically for Indian builders who enter into **development agreements** with landowners. The system automates complex calculations and ensures legal compliance.

### Key Features

✅ **Agreement Management** - The legal foundation of every project
- Automatic calculation of development end dates
- Rent calculation based on possession status
- Financial expense computation (stamp duty, registration, legal fees)
- Real value per acre calculation

✅ **Project Management** - Track multiple agreements per project
- Project lifecycle tracking (Draft → Land Locked → Construction → Possession → Completed)
- Aggregate land and entitlement calculations
- Multi-agreement project support

✅ **Building & Unit Management**
- Create buildings with land validation
- Gala (unit) management with area validation
- Automatic remaining area calculations

✅ **Ownership Allocation**
- Assign units to owners based on free built-up commitments
- Validation of owner entitlements
- Builder vs Owner inventory segregation

✅ **Comprehensive Dashboards**
- Builder dashboard with all key metrics
- Owner dashboard for specific agreements
- Real-time financial and possession tracking

## 🏛️ Legal & Financial Concepts

### Agreement (The Foundation)

Every agreement stores:
- **Survey Number** & Land Area (with gunta parsing)
- **Land Owner** details
- **Development Period** (in months)
- **Possession Status** (Given/Not Given) - Critical for rent calculation
- **Owner Entitlements**: Free Built-up Area & Free Carpet Area

### Automatic Calculations

The system automatically calculates:

1. **Development End Date** = Start Date + Development Period
2. **Rent Months** = 
   - 0 if possession given
   - Full period if possession not given
3. **Total Rent** = Land Area (in sqft) × Rent/sqft × Rent Months
4. **Agreement Value** = Free BU Area × Construction Cost/sqft
5. **Financial Expenses**:
   - Deposit (10% of agreement value)
   - Stamp Duty (5%)
   - Registration (1%)
   - Legal Charges (0.5%)
   - Handling Charges (0.5%)
6. **Real Value per Acre** = (Total Expenses + Total Rent) / Land Acres

### Validation Rules

- ✅ No building without land mapping
- ✅ Building area cannot exceed survey land
- ✅ Gala total area must match building area
- ✅ Owner galas must match free BU commitment
- ✅ Builder cannot sell owner-assigned galas
- ✅ Possession requires full owner allocation

## 🛠️ Tech Stack

### Backend
- **FastAPI** - Modern Python web framework
- **MongoDB** - Document database
- **PyMongo** - MongoDB driver
- **JWT Authentication** - Secure API access
- **Pydantic** - Data validation

### Frontend
- **Next.js 14** - React framework
- **Tailwind CSS** - Styling
- **shadcn/ui** - UI components
- **Axios** - API client

### Architecture
```
/app
├── backend/               # FastAPI Backend
│   ├── common/           # Utility modules
│   │   ├── area_utils.py      # Gunta/Acre parsing
│   │   ├── date_utils.py      # Date calculations
│   │   ├── financial_utils.py # Financial computations
│   │   └── validation_utils.py # Business rules
│   ├── core/             # Core configuration
│   │   ├── config.py
│   │   ├── database.py
│   │   └── security.py
│   ├── modules/          # Feature modules
│   │   ├── auth/         # Authentication
│   │   ├── agreement/    # Agreement management
│   │   ├── project/      # Project management
│   │   ├── building/     # Building management
│   │   ├── gala/         # Unit management
│   │   ├── ownership/    # Allocation logic
│   │   └── dashboard/    # Analytics
│   └── api/              # API endpoints
│       └── endpoints/
├── app/                  # Next.js Frontend
│   ├── page.js           # Main application
│   └── api/proxy/        # Backend proxy
└── components/ui/        # UI components
```

## 🚀 Getting Started

### Prerequisites
- Python 3.11+
- Node.js 18+
- MongoDB running on localhost:27017

### Backend Setup

The backend is already running via supervisor on port 8000.

To check status:
```bash
sudo supervisorctl status fastapi
```

To view logs:
```bash
tail -f /var/log/supervisor/fastapi.out.log
```

### Frontend Setup

The frontend is running on port 3000.

```bash
cd /app
yarn install  # If needed
yarn dev
```

### Access the Application

- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8000
- **API Docs**: http://localhost:8000/docs

## 📊 Usage Examples

### 1. Register a Builder

```bash
curl -X POST http://localhost:8000/api/auth/register \
  -H "Content-Type: application/json" \
  -d '{
    "email": "builder@example.com",
    "password": "secure123",
    "full_name": "ABC Developers",
    "role": "Builder"
  }'
```

### 2. Create an Agreement

```bash
curl -X POST http://localhost:8000/api/agreements/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -d '{
    "survey_no": "123/A",
    "land_owner": "Mr. Sharma",
    "land_area": "2 acres 15 guntas",
    "development_period_months": 24,
    "possession_status": "Not Given",
    "rent_per_sqft": 2.5,
    "free_builtup_area": 5000,
    "free_carpet_area": 4000,
    "construction_cost_per_sqft": 2000
  }'
```

**Response includes automatic calculations:**
```json
{
  "id": "...",
  "land_area_guntas": 95.0,
  "development_end_date": "2028-01-01T...",
  "rent_months": 24,
  "total_rent": 6207300.0,
  "agreement_value": 10000000.0,
  "deposit": 1000000.0,
  "stamp_duty": 500000.0,
  "registration": 100000.0,
  "total_agreement_expenses": 1700000.0,
  "real_value_per_acre": 3329389.47
}
```

### 3. Get Builder Dashboard

```bash
curl -X GET http://localhost:8000/api/dashboard/builder \
  -H "Authorization: Bearer YOUR_TOKEN"
```

## 🎯 Core Business Rules

### Possession Logic
- **NOT GIVEN** → Rent applies for full development period
- **GIVEN** → Rent stops at possession date
- Dashboard reflects rent payable vs rent stopped

### Allocation Rules
1. Create Buildings (with land validation)
2. Create Galas in buildings (area must match)
3. Assign Galas to Owners (must match free BU commitment)
4. Give Possession (only after full allocation)

### Financial Transparency
All calculations are transparent and auditable:
- Agreement expenses broken down
- Rent calculations visible
- Real value per acre computed
- Dashboard shows comprehensive metrics

## 📈 Dashboard Metrics

### Builder Dashboard
- Total land acquired (acres/guntas)
- Total free BU/CP committed
- Possession given vs pending
- Rent payable vs stopped
- Builder saleable inventory
- Owner allocated inventory

### Owner Dashboard
- Land contributed
- Free entitlements (BU & CP)
- Allocation status
- Assigned galas/units
- Possession status

## 🔒 Security

- JWT-based authentication
- Password hashing with bcrypt
- Role-based access (Builder/Owner)
- API endpoint protection

## 📝 API Documentation

Interactive API documentation available at:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## 🧪 Testing

Test the complete flow:
```bash
# 1. Register
# 2. Create Agreement
# 3. View Dashboard
# 4. Create Project
# 5. Add Buildings
# 6. Create Units
# 7. Allocate to Owners
```

## 💡 Design Principles

1. **Accuracy > Speed** - All calculations are precise and auditable
2. **Legal Compliance** - Follows Indian real estate practices
3. **Automatic Calculations** - Reduces manual errors
4. **Validation First** - Strong business rule enforcement
5. **Reusable Utilities** - Common calculations shared across modules

## 🎨 UI Features

- Clean, professional interface
- Step-based guided workflows
- Real-time calculation display
- Responsive design
- Color-coded status indicators
- Comprehensive data tables

## 🚧 Future Enhancements

- [ ] Document upload (agreements, plans)
- [ ] Payment tracking integration
- [ ] Email notifications
- [ ] Reports generation (PDF)
- [ ] Multi-language support
- [ ] Mobile app
- [ ] Advanced analytics charts
- [ ] Audit trail logging

## 📞 Support

For issues or questions:
1. Check API documentation at `/docs`
2. Review validation messages
3. Check server logs
4. Verify MongoDB connection

## 🏆 Key Differentiators

This ERP is specifically designed for Indian builders with:
- ✅ Gunta/Acre land measurement support
- ✅ Indian financial calculations (stamp duty, etc.)
- ✅ Development agreement focus
- ✅ Possession-based rent logic
- ✅ Owner entitlement tracking
- ✅ Legally auditable calculations

---

**Built with precision for Indian real estate developers** 🏗️
