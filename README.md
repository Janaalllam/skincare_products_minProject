# n8n Skincare Product Classifier

A comprehensive workflow automation system that classifies skincare products using n8n, Python, and Supabase. This project takes product data from webhooks or Google Sheets, processes it through intelligent Python classification algorithms, and stores results in a Supabase database.

## 🌟 Features

- **Multi-Input Support**: Accept data via webhooks or Google Sheets
- **Intelligent Classification**: Automated product categorization using Python
- **Database Integration**: Store results in Supabase with automatic logging
- **Real-time Processing**: Process products in real-time via n8n workflows
- **Comprehensive Analytics**: Built-in classification statistics and reporting
- **Error Handling**: Robust error handling with detailed logging

## 📋 Classification Categories

The system automatically classifies products across multiple dimensions:

- **Price Category**: Budget, Mid-range, Premium, Luxury
- **Product Category**: Moisturizer, Cleanser, Treatment, Sunscreen, Toner, Exfoliant
- **Age Group**: Teen, Young Adult, Mature, All Ages
- **Ingredient Focus**: Hydrating, Brightening, Anti-aging, Protective, Clarifying
- **Usage Time**: Morning, Evening, Both

## 🏗️ Project Structure

```
n8n-skincare-classifier/
├── scripts/
│   └── product_classifier.py      # Main Python classification script
├── data/
│   ├── sample_products.csv        # Sample data in CSV format
│   └── sample_products.json       # Sample data in JSON format
├── workflows/
│   └── skincare_product_classifier_workflow.json  # n8n workflow
├── config/
│   ├── .env.template             # Environment configuration template
│   └── supabase_schema.sql       # Database schema setup
├── logs/                         # Application logs
├── temp/                         # Temporary files
├── exports/                      # Export outputs
├── requirements.txt              # Python dependencies
├── setup.py                     # Automated setup script
└── README.md                    # This file
```

## 🚀 Quick Start

### 1. Prerequisites

- **Python 3.8+** - For running the classification script
- **Node.js & npm** - For installing n8n
- **Supabase Account** - For database storage
- **Google Sheets API** (optional) - If using Google Sheets input

### 2. Installation

**Option A: Automated Setup (Recommended)**
```bash
# Clone or download the project
cd n8n-skincare-classifier

# Run the automated setup script
python setup.py
```

**Option B: Manual Setup**
```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Create necessary directories
mkdir logs temp exports

# Copy environment template
cp config/.env.template .env
```

### 3. Configuration

#### Environment Setup
Edit the `.env` file with your actual configuration:

```env
# Supabase Configuration
SUPABASE_URL=https://your-project.supabase.co
SUPABASE_ANON_KEY=your-anon-key-here
SUPABASE_SERVICE_KEY=your-service-key-here

# Google Sheets (if using)
GOOGLE_SHEETS_CLIENT_ID=your-client-id
GOOGLE_SHEETS_CLIENT_SECRET=your-client-secret
GOOGLE_SHEETS_REFRESH_TOKEN=your-refresh-token
```

#### Database Setup
1. Create a new Supabase project
2. Run the SQL schema in `config/supabase_schema.sql` in your Supabase SQL Editor
3. Configure Row Level Security policies as needed

#### n8n Setup
1. Install n8n globally:
   ```bash
   npm install -g n8n
   ```

2. Start n8n:
   ```bash
   n8n start
   ```

3. Import the workflow:
   - Open n8n in your browser (usually http://localhost:5678)
   - Import `workflows/skincare_product_classifier_workflow.json`
   - Configure credentials for Supabase and Google Sheets

## 📊 Usage

### Testing the Python Script

Test the classification script with sample data:

```bash
# Activate virtual environment
source venv/bin/activate  # or venv\Scripts\activate on Windows

# Test with JSON input
python scripts/product_classifier.py --input data/sample_products.json

# Test with CSV input (convert to JSON first)
python scripts/product_classifier.py --input data/sample_products.csv --format json

# Get help
python scripts/product_classifier.py --help
```

### Using the n8n Workflow

#### Via Webhook
Send POST request to your n8n webhook URL:

```bash
curl -X POST https://your-n8n-instance.com/webhook/skincare-products \
  -H "Content-Type: application/json" \
  -d '{
    "products": [
      {
        "Product_ID": 1,
        "Product_Name": "Hydrating Cream",
        "Skin_Type": "Dry",
        "Price": 200,
        "Brand": "GlowCare"
      }
    ]
  }'
```

#### Via Google Sheets
1. Create a Google Sheet with columns: `Product_ID`, `Product_Name`, `Skin_Type`, `Price`, `Brand`
2. Configure the Google Sheets node in n8n with your sheet ID
3. The workflow will automatically process new data

## 🔧 Configuration Options

### Python Script Parameters

```bash
python scripts/product_classifier.py [options]

Options:
  --input, -i    Input JSON string or file path
  --output, -o   Output file path (optional)
  --format, -f   Output format: json or csv (default: json)
```

### Customizing Classifications

Edit the `ProductClassifier` class in `scripts/product_classifier.py`:

```python
# Modify price ranges
self.price_ranges = {
    "budget": (0, 150),
    "mid-range": (150, 250),
    "premium": (250, 400),
    "luxury": (400, float('inf'))
}

# Add new product categories
self.product_categories = {
    "moisturizer": ["cream", "lotion", "moisturizer", "hydrating"],
    "new_category": ["keyword1", "keyword2"]
}
```

## 📈 Data Flow

```mermaid
graph LR
    A[Webhook/Google Sheets] --> B[n8n Workflow]
    B --> C[Data Processing]
    C --> D[Python Classifier]
    D --> E[Format Results]
    E --> F[Save to Supabase]
    F --> G[Response/Logging]
```

1. **Input**: Data received via webhook or Google Sheets
2. **Processing**: n8n processes and formats the input data
3. **Classification**: Python script classifies products using predefined rules
4. **Storage**: Results saved to Supabase database
5. **Response**: Success/error response with processing summary

## 🗃️ Database Schema

### Main Table: `skincare_products_classified`
```sql
- id (SERIAL PRIMARY KEY)
- product_id (INTEGER UNIQUE)
- product_name (VARCHAR)
- skin_type (VARCHAR)
- price (DECIMAL)
- brand (VARCHAR)
- price_category (VARCHAR)
- product_category (VARCHAR)
- age_group (VARCHAR)
- ingredients_focus (VARCHAR)
- usage_time (VARCHAR)
- classification_timestamp (TIMESTAMP)
- processing_status (VARCHAR)
```

### Logging Table: `processing_logs`
```sql
- id (SERIAL PRIMARY KEY)
- workflow_execution_id (VARCHAR)
- source_type (VARCHAR)
- total_products (INTEGER)
- successful_count (INTEGER)
- failed_count (INTEGER)
- execution_timestamp (TIMESTAMP)
- summary (JSONB)
```

## 📊 Sample Data

The project includes sample skincare product data:

| Product_ID | Product_Name | Skin_Type | Price | Brand |
|------------|--------------|-----------|-------|-------|
| 1 | Hydrating Cream | Dry | 200 | GlowCare |
| 2 | Oil Control Gel | Oily | 180 | PureSkin |
| 3 | SPF 50 Sunscreen | Combination | 250 | SunShield |
| 4 | Vitamin C Serum | All | 300 | BrightTone |
| 5 | Night Repair Mask | Dry | 220 | GlowCare |

## 🔍 API Response Example

```json
{
  "status": "completed",
  "total_products_processed": 5,
  "successful_classifications": 5,
  "failed_classifications": 0,
  "timestamp": "2025-08-16T16:51:34.000Z",
  "message": "Successfully processed 5 products, 0 failed"
}
```

## 🛠️ Troubleshooting

### Common Issues

1. **Python Script Fails**
   - Check Python version (3.8+ required)
   - Ensure all dependencies are installed
   - Verify input data format

2. **n8n Workflow Errors**
   - Check credentials configuration
   - Verify webhook URL and permissions
   - Review n8n execution logs

3. **Supabase Connection Issues**
   - Verify URL and API keys
   - Check database schema setup
   - Review Row Level Security policies

4. **Google Sheets Integration**
   - Verify OAuth credentials
   - Check sheet permissions
   - Ensure proper column headers

### Logs and Debugging

- **Python logs**: Check `logs/classifier.log`
- **n8n logs**: Available in n8n interface
- **Supabase logs**: Available in Supabase dashboard

## 🚀 Advanced Usage

### Batch Processing
Process multiple products in batches:

```python
# Large dataset processing
python scripts/product_classifier.py \
  --input large_dataset.json \
  --output results.json \
  --format json
```

### Custom Workflows
Create custom n8n workflows by:
1. Duplicating the existing workflow
2. Modifying input/output nodes
3. Adding custom processing logic
4. Configuring different databases

## 📝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🤝 Support

- **Issues**: Report bugs and issues in the GitHub repository
- **Documentation**: Check this README and inline code comments
- **Community**: Join discussions in the project's GitHub page

## 🔮 Future Enhancements

- [ ] Machine learning-based classification
- [ ] Support for additional input formats (XML, CSV direct import)
- [ ] Real-time analytics dashboard
- [ ] Batch processing optimization
- [ ] Multi-language product support
- [ ] Advanced ingredient analysis
- [ ] Integration with e-commerce platforms

## 📞 Contact

For questions, suggestions, or support, please create an issue in the repository or contact the maintainers.

---

**Made with ❤️ for the skincare industry and automation enthusiasts**
