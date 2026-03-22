import datetime

def get_conference_info():
    return {
        "date": "March 22, 2026",
        "location": "Google Cloud Space, Tech Park, San Francisco, CA",
        "description": "Join us for a 1-day deep dive into Google Cloud Technologies."
    }

def get_schedule():
    return [
        {
            "id": "t1",
            "title": "Keynote: The Future of Serverless on Google Cloud",
            "speakers": ["john_doe", "jane_smith"],
            "category": "Serverless",
            "description": "An overview of what is coming for Cloud Run, Cloud Functions, and App Engine.",
            "time": "09:00 AM - 10:00 AM",
            "type": "talk"
        },
        {
            "id": "t2",
            "title": "Scaling Data Pipelines with Dataflow",
            "speakers": ["alice_jones"],
            "category": "Data & AI",
            "description": "Learn how to build resilient, auto-scaling pipelines using Apache Beam and Cloud Dataflow.",
            "time": "10:15 AM - 11:15 AM",
            "type": "talk"
        },
        {
            "id": "t3",
            "title": "Securing Your Infrastructure with BeyondCorp",
            "speakers": ["bob_williams", "charlie_brown"],
            "category": "Security",
            "description": "Deep dive into zero-trust security and BeyondCorp Enterprise.",
            "time": "11:30 AM - 12:30 PM",
            "type": "talk"
        },
        {
            "id": "lunch",
            "title": "Lunch Break",
            "speakers": [],
            "category": "Break",
            "description": "Network with attendees and grab some food.",
            "time": "12:30 PM - 01:30 PM",
            "type": "break"
        },
        {
            "id": "t4",
            "title": "Kubernetes the Google Way (GKE)",
            "speakers": ["diana_prince"],
            "category": "Containers",
            "description": "Best practices for deploying and managing production clusters in GKE.",
            "time": "01:30 PM - 02:30 PM",
            "type": "talk"
        },
        {
            "id": "t5",
            "title": "Machine Learning Workflows in Vertex AI",
            "speakers": ["edward_teach"],
            "category": "Data & AI",
            "description": "End-to-end MLOps using Google Cloud's Vertex AI platform.",
            "time": "02:45 PM - 03:45 PM",
            "type": "talk"
        },
        {
            "id": "t6",
            "title": "Architecting Multi-Region Spanner Databases",
            "speakers": ["fiona_gallagher"],
            "category": "Databases",
            "description": "Deep dive into Cloud Spanner's true-time architecture and multi-region setups.",
            "time": "04:00 PM - 05:00 PM",
            "type": "talk"
        },
        {
            "id": "t7",
            "title": "Optimizing Cloud Costs and FinOps",
            "speakers": ["george_costanza", "elaine_benes"],
            "category": "Operations",
            "description": "Strategies to monitor, govern, and optimize your GCP billing and usage.",
            "time": "05:15 PM - 06:15 PM",
            "type": "talk"
        },
        {
            "id": "t8",
            "title": "Closing Panel: What's Next in Cloud?",
            "speakers": ["john_doe", "alice_jones", "diana_prince"],
            "category": "Panel",
            "description": "Q&A session and closing remarks.",
            "time": "06:30 PM - 07:30 PM",
            "type": "talk"
        },
        {
            "id": "t9",
            "title": "Building Modern CI/CD with Cloud Build",
            "speakers": ["elaine_benes"],
            "category": "Operations",
            "description": "Deep dive into Cloud Build and continuous delivery principles.",
            "time": "07:45 PM - 08:45 PM",
            "type": "talk"
        },
        {
            "id": "t10",
            "title": "The State of Cloud Networking",
            "speakers": ["bob_williams"],
            "category": "Networking",
            "description": "Overview of VPCs, Cloud Interconnect, and advanced networking.",
            "time": "09:00 PM - 10:00 PM",
            "type": "talk"
        }
    ]

def get_speakers():
    return {
        "john_doe": {
            "id": "john_doe",
            "first_name": "John",
            "last_name": "Doe",
            "linkedin": "https://linkedin.com/in/johndoe-cloud"
        },
        "jane_smith": {
            "id": "jane_smith",
            "first_name": "Jane",
            "last_name": "Smith",
            "linkedin": "https://linkedin.com/in/janesmith-gcp"
        },
        "alice_jones": {
            "id": "alice_jones",
            "first_name": "Alice",
            "last_name": "Jones",
            "linkedin": "https://linkedin.com/in/alicejones-data"
        },
        "bob_williams": {
            "id": "bob_williams",
            "first_name": "Bob",
            "last_name": "Williams",
            "linkedin": "https://linkedin.com/in/bobwilliams-sec"
        },
        "charlie_brown": {
            "id": "charlie_brown",
            "first_name": "Charlie",
            "last_name": "Brown",
            "linkedin": "https://linkedin.com/in/charliebrown-sec"
        },
        "diana_prince": {
            "id": "diana_prince",
            "first_name": "Diana",
            "last_name": "Prince",
            "linkedin": "https://linkedin.com/in/dianaprince-gke"
        },
        "edward_teach": {
            "id": "edward_teach",
            "first_name": "Edward",
            "last_name": "Teach",
            "linkedin": "https://linkedin.com/in/edwardteach-ai"
        },
        "fiona_gallagher": {
            "id": "fiona_gallagher",
            "first_name": "Fiona",
            "last_name": "Gallagher",
            "linkedin": "https://linkedin.com/in/fionagallagher-db"
        },
        "george_costanza": {
            "id": "george_costanza",
            "first_name": "George",
            "last_name": "Costanza",
            "linkedin": "https://linkedin.com/in/georgecostanza-finops"
        },
        "elaine_benes": {
            "id": "elaine_benes",
            "first_name": "Elaine",
            "last_name": "Benes",
            "linkedin": "https://linkedin.com/in/elainebenes-ops"
        }
    }

def get_enriched_schedule(search_query="", category_filter=""):
    schedule = get_schedule()
    speakers_db = get_speakers()
    
    enriched = []
    search_query = search_query.lower()
    category_filter = category_filter.lower()
    
    for item in schedule:
        # Resolve speakers
        item_speakers = [speakers_db[sid] for sid in item.get("speakers", []) if sid in speakers_db]
        item["speaker_details"] = item_speakers
        
        # Filtering logic
        if search_query or category_filter:
            if item["type"] == "break":
                # Exclude breaks if category filter is active, unless search matches it
                if category_filter:
                    continue
                if search_query and search_query in item["title"].lower():
                    enriched.append(item)
                continue
                
            match = True
            
            if category_filter:
                if item.get("category", "").lower() != category_filter:
                    match = False
                    
            if match and search_query:
                search_match = False
                if search_query in item["title"].lower():
                    search_match = True
                elif search_query in item["category"].lower():
                    search_match = True
                else:
                    for s in item_speakers:
                        if search_query in s["first_name"].lower() or search_query in s["last_name"].lower():
                            search_match = True
                            break
                match = search_match
            
            if match:
                enriched.append(item)
        else:
            enriched.append(item)
            
    return enriched
