# Fills the SKILLS table with a starter list so employers are not stuck with
# only the few skills that workers happened to type in.
# Safe to run on a database that already has some of these (case-insensitive).

from django.db import migrations

STARTER_SKILLS = {
    "Construction & Repair": [
        "Carpenter", "Electrician", "Plumber", "Mason", "Welder", "Painter",
        "Roofer", "Tile Setter", "Aircon Technician", "Appliance Repair",
        "Mechanic", "Handyman",
    ],
    "Home & Cleaning": [
        "Housekeeper", "Cleaner", "Dishwasher", "Laundry Service", "Gardener",
        "Nanny", "Caregiver", "Pest Control",
    ],
    "Food & Hospitality": [
        "Baker", "Cook", "Chef", "Barista", "Caterer", "Waiter / Waitress",
    ],
    "Beauty & Wellness": [
        "Make up Artist", "Hair Stylist", "Barber", "Nail Technician",
        "Massage Therapist",
    ],
    "Tech & Creative": [
        "Programmer", "Developer", "Web Designer", "Graphic Designer",
        "Video Editor", "Photographer", "Videographer", "IT Support",
        "Social Media Manager", "Writer",
    ],
    "Education & Office": [
        "Tutor", "Virtual Assistant", "Data Encoder", "Translator", "Bookkeeper",
    ],
    "Transport & Delivery": [
        "Driver", "Delivery Rider", "Mover / Helper",
    ],
    "Other Services": [
        "Tailor / Seamstress", "Security Guard", "Event Host", "Musician",
    ],
}


def seed_skills(apps, schema_editor):
    Skill = apps.get_model("core", "Skill")
    for category, names in STARTER_SKILLS.items():
        for name in names:
            skill = Skill.objects.filter(skill_name__iexact=name).first()
            if skill is None:
                Skill.objects.create(skill_name=name, category=category)
            elif not skill.category:
                skill.category = category
                skill.save(update_fields=["category"])


class Migration(migrations.Migration):

    dependencies = [
        ("core", "0002_message"),
    ]

    operations = [
        # Reverse does nothing on purpose: jobs/workers may already use these skills.
        migrations.RunPython(seed_skills, migrations.RunPython.noop),
    ]
