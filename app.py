from flask import Flask, render_template, request, redirect, url_for, flash
from datetime import datetime

app = Flask(__name__)
app.secret_key = 'your_travel_secret_key'

# In-memory database for destinations
# In a real app, this would be a persistent database (e.g., SQLite, PostgreSQL)
destinations_data = [
    {
        "id": 1,
        "name": "Kyoto, Japan",
        "region": "Asia",
        "description": "Ancient temples, traditional gardens, geishas, and cherry blossoms.",
        "image": "kyoto.jpg",
        "added_date": datetime(2023, 1, 15)
    },
    {
        "id": 2,
        "name": "Santorini, Greece",
        "region": "Europe",
        "description": "Whitewashed villages, stunning sunsets, and volcanic beaches.",
        "image": "santorini.jpg",
        "added_date": datetime(2023, 3, 20)
    },
    {
        "id": 3,
        "name": "Machu Picchu, Peru",
        "region": "South America",
        "description": "Lost city of the Incas, nestled high in the Andes Mountains.",
        "image": "machu_picchu.jpg",
        "added_date": datetime(2023, 5, 10)
    },
    {
        "id": 4,
        "name": "Banff National Park, Canada",
        "region": "North America",
        "description": "Rugged mountains, turquoise lakes, and abundant wildlife.",
        "image": "banff.jpg",
        "added_date": datetime(2023, 7, 1)
    }
]

next_destination_id = max([d['id'] for d in destinations_data]) + 1 if destinations_data else 1

@app.route('/')
def index():
    region_filter = request.args.get('region', '').strip()
    
    filtered_destinations = []
    if region_filter:
        filtered_destinations = [d for d in destinations_data if d['region'].lower() == region_filter.lower()]
    else:
        filtered_destinations = destinations_data
    
    # Sort by added date, newest first
    sorted_destinations = sorted(filtered_destinations, key=lambda d: d['added_date'], reverse=True)
    
    # Get unique regions for the filter dropdown
    all_regions = sorted(list(set(d['region'] for d in destinations_data)))
    
    return render_template('index.html', 
                           destinations=sorted_destinations, 
                           all_regions=all_regions, 
                           selected_region=region_filter)

@app.route('/add_destination', methods=['GET', 'POST'])
def add_destination():
    global next_destination_id
    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        region = request.form.get('region', '').strip()
        description = request.form.get('description', '').strip()
        image = request.form.get('image', '').strip() # Assuming image filename is provided

        if not name or not region or not description:
            flash("Name, Region, and Description are required!", 'danger')
            return render_template('add_destination.html', 
                                   name=name, region=region, description=description, image=image)
        
        new_destination = {
            "id": next_destination_id,
            "name": name,
            "region": region,
            "description": description,
            "image": image if image else "default.jpg", # Use a default image if none provided
            "added_date": datetime.now()
        }
        destinations_data.append(new_destination)
        next_destination_id += 1
        flash(f"'{name}' added to your bucket list!", 'success')
        return redirect(url_for('index'))
    
    return render_template('add_destination.html')

# Optional: Detail page for a single destination (for more info or actions)
@app.route('/destination/<int:destination_id>')
def destination_detail(destination_id):
    destination = next((d for d in destinations_data if d['id'] == destination_id), None)
    if destination:
        return render_template('destination_detail.html', destination=destination)
    flash("Destination not found.", 'danger')
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True, port=5029)