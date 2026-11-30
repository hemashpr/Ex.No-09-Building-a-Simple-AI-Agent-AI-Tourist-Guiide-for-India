import textwrap

# Destination knowledge base: estimated cost per person per day (INR).
destinations = [
    {
        "name": "Taj Mahal, Agra",
        "state": "Uttar Pradesh",
        "category": "heritage",
        "cost_per_day": 2500,
        "season": "Oct-Apr",
        "description": "The iconic white-marble mausoleum and a UNESCO World Heritage Site.",
    },
    {
        "name": "Jaipur City",
        "state": "Rajasthan",
        "category": "heritage",
        "cost_per_day": 3000,
        "season": "Oct-Mar",
        "description": "Explore forts, palaces, historic streets and the Pink City's architecture.",
    },
    {
        "name": "Hampi",
        "state": "Karnataka",
        "category": "heritage",
        "cost_per_day": 2200,
        "season": "Nov-Feb",
        "description": "A remarkable landscape of Vijayanagara-era temples and ruins.",
    },
    {
        "name": "Varanasi",
        "state": "Uttar Pradesh",
        "category": "spiritual",
        "cost_per_day": 2000,
        "season": "Oct-Mar",
        "description": "An ancient city known for its ghats and Ganga riverfront.",
    },
    {
        "name": "Rishikesh",
        "state": "Uttarakhand",
        "category": "spiritual",
        "cost_per_day": 2500,
        "season": "Sep-Nov, Feb-May",
        "description": "A Himalayan foothill town known for yoga and river-side ashrams.",
    },
    {
        "name": "Goa Beaches",
        "state": "Goa",
        "category": "beach",
        "cost_per_day": 3500,
        "season": "Nov-Feb",
        "description": "Coastal beaches, Portuguese heritage and a lively seaside atmosphere.",
    },
    {
        "name": "Andaman Islands",
        "state": "Andaman and Nicobar Islands",
        "category": "beach",
        "cost_per_day": 5500,
        "season": "Nov-Apr",
        "description": "Clear water, coral reefs and island beaches.",
    },
    {
        "name": "Coorg",
        "state": "Karnataka",
        "category": "adventure",
        "cost_per_day": 4000,
        "season": "Oct-Mar",
        "description": "Western Ghats landscapes, coffee estates and outdoor activities.",
    },
    {
        "name": "Spiti Valley",
        "state": "Himachal Pradesh",
        "category": "adventure",
        "cost_per_day": 5000,
        "season": "May-Oct",
        "description": "High-altitude Himalayan terrain, monasteries and mountain roads.",
    },
    {
        "name": "Munnar",
        "state": "Kerala",
        "category": "hill_station",
        "cost_per_day": 3500,
        "season": "Sep-Mar",
        "description": "Tea gardens, rolling hills and cool-weather viewpoints.",
    },
    {
        "name": "Kaziranga National Park",
        "state": "Assam",
        "category": "wildlife",
        "cost_per_day": 4500,
        "season": "Nov-Apr",
        "description": "A wildlife reserve famous for the one-horned rhinoceros.",
    },
    {
        "name": "Alleppey",
        "state": "Kerala",
        "category": "nature",
        "cost_per_day": 4000,
        "season": "Oct-Mar",
        "description": "Kerala backwaters, canals and houseboat experiences.",
    },
]


def perceive(profile):
    """Read the tourist's interest, trip duration and daily budget."""
    interest = profile["interest"].strip().lower()
    days = int(profile["days"])
    budget = int(profile["daily_budget"])

    if days < 1 or budget < 1:
        raise ValueError("Trip days and daily budget must be positive.")

    print("PERCEPTION")
    print(f"Interest     : {interest}")
    print(f"Trip duration: {days} days")
    print(f"Daily budget : Rs. {budget:,}")
    return {"interest": interest, "days": days, "daily_budget": budget}


def reason(goal):
    """Filter destinations by the requested category and daily budget."""
    category_matches = [
        place for place in destinations
        if place["category"] == goal["interest"]
    ]
    affordable = [
        place for place in category_matches
        if place["cost_per_day"] <= goal["daily_budget"]
    ]

    if affordable:
        selected = sorted(affordable, key=lambda place: place["cost_per_day"])
        print("\nREASONING")
        print(f"Found {len(selected)} {goal['interest']} destination(s) within budget.")
    elif category_matches:
        selected = sorted(category_matches, key=lambda place: place["cost_per_day"])
        print("\nREASONING")
        print("No exact-budget match. Showing destinations in this category from lowest cost.")
    else:
        raise ValueError(f"No destinations are listed for category: {goal['interest']}")

    return selected


def plan(goal, selected):
    """Allocate up to three consecutive days to each destination."""
    remaining = goal["days"]
    itinerary = []
    index = 0

    while remaining > 0:
        place = selected[index % len(selected)]
        allocated_days = min(3, remaining)

        itinerary.append({
            "destination": place,
            "days": allocated_days,
            "cost": allocated_days * place["cost_per_day"],
        })

        remaining -= allocated_days
        index += 1

    return itinerary


def act(goal, itinerary):
    """Print the itinerary and total estimated cost."""
    print("\nRECOMMENDED INDIA ITINERARY")
    print("=" * 64)

    day_number = 1
    total_cost = 0

    for stop in itinerary:
        place = stop["destination"]
        first_day = day_number
        last_day = day_number + stop["days"] - 1

        print(f"Days {first_day}-{last_day}: {place['name']} ({place['state']})")
        print(f"Category : {place['category'].replace('_', ' ').title()}")
        print(f"Season   : {place['season']}")
        print(f"Estimate : Rs. {place['cost_per_day']:,} per day")
        print(textwrap.fill(place["description"], width=64))
        print(f"Block cost: Rs. {stop['cost']:,}\n")

        total_cost += stop["cost"]
        day_number = last_day + 1

    print("-" * 64)
    print(f"Trip duration       : {goal['days']} days")
    print(f"Estimated total cost: Rs. {total_cost:,}")
    print("Note: Estimates are illustrative and exclude inter-city travel unless stated.")


def run_agent(profile):
    """Perceive -> Reason -> Plan -> Act."""
    goal = perceive(profile)
    selected = reason(goal)
    itinerary = plan(goal, selected)
    act(goal, itinerary)


sample_profiles = [
    {
        "name": "Ananya - Budget Heritage Traveller",
        "interest": "heritage",
        "days": 6,
        "daily_budget": 3000,
    },
    {
        "name": "Rohan - Adventure Seeker",
        "interest": "adventure",
        "days": 5,
        "daily_budget": 5000,
    },
    {
        "name": "Family - Beach Holiday",
        "interest": "beach",
        "days": 7,
        "daily_budget": 6000,
    },
]


if __name__ == "__main__":
    for profile in sample_profiles:
        print("\n" + "#" * 64)
        print(profile["name"].upper())
        print("#" * 64)
        run_agent(profile)
