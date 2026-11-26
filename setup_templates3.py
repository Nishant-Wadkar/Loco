import os

files = {
    "templates/core/events.html": """{% extends 'base.html' %}
{% block content %}
<div class="flex justify-between items-center mb-6">
    <h2 class="text-2xl font-extrabold text-slate-900 flex items-center gap-2"><i data-lucide="calendar" class="text-blue-500"></i> Events</h2>
    <button class="bg-blue-500 text-white px-5 py-2 rounded-full text-sm font-bold shadow-sm hover:bg-blue-600 transition">Create</button>
</div>
<div class="space-y-6">
    <!-- Dummy Event -->
    <div class="bg-white rounded-3xl overflow-hidden border border-slate-100 shadow-sm transition hover:shadow-md">
        <div class="h-32 bg-gradient-to-r from-blue-400 to-indigo-500 flex items-center justify-center text-white relative">
            <div class="absolute top-4 left-4 bg-white/20 backdrop-blur-md rounded-xl p-2 text-center border border-white/30">
                <p class="text-xs font-bold uppercase">Oct</p>
                <p class="text-xl font-extrabold leading-none">24</p>
            </div>
            <i data-lucide="party-popper" class="w-16 h-16 opacity-50"></i>
        </div>
        <div class="p-5">
            <h3 class="font-extrabold text-lg text-slate-900 mb-1">Ganesh Utsav Meeting</h3>
            <p class="text-sm text-slate-500 mb-4 flex items-center gap-1.5 font-medium"><i data-lucide="map-pin" class="w-4 h-4"></i> Skyline Towers Clubhouse</p>
            <div class="flex items-center justify-between">
                <div class="flex -space-x-2">
                    <div class="w-8 h-8 rounded-full bg-blue-100 border-2 border-white flex items-center justify-center text-xs font-bold text-blue-600 z-30">R</div>
                    <div class="w-8 h-8 rounded-full bg-green-100 border-2 border-white flex items-center justify-center text-xs font-bold text-green-600 z-20">A</div>
                    <div class="w-8 h-8 rounded-full bg-slate-100 border-2 border-white flex items-center justify-center text-xs font-bold text-slate-600 z-10">+12</div>
                </div>
                <button class="bg-slate-100 text-slate-700 font-bold text-sm px-4 py-2 rounded-full hover:bg-slate-200">Join Event</button>
            </div>
        </div>
    </div>
</div>
{% endblock %}""",
    
    "templates/core/businesses.html": """{% extends 'base.html' %}
{% block content %}
<div class="flex justify-between items-center mb-6">
    <h2 class="text-2xl font-extrabold text-slate-900 flex items-center gap-2"><i data-lucide="store" class="text-amber-500"></i> Local Businesses</h2>
    <button class="bg-amber-500 text-white px-5 py-2 rounded-full text-sm font-bold shadow-sm hover:bg-amber-600 transition">Add Listing</button>
</div>
<div class="grid sm:grid-cols-2 gap-4">
    <!-- Dummy Business -->
    <div class="bg-white rounded-3xl p-4 border border-slate-100 shadow-sm flex flex-col items-center text-center hover:shadow-md transition">
        <div class="w-16 h-16 rounded-full bg-amber-50 text-amber-500 flex items-center justify-center mb-3">
            <i data-lucide="coffee" class="w-8 h-8"></i>
        </div>
        <h3 class="font-bold text-slate-900">Brew & Bites Cafe</h3>
        <p class="text-xs font-bold text-primary mb-2">Cafe & Bakery</p>
        <p class="text-[11px] text-slate-500 mb-4 px-2">Best coffee in the neighborhood. Show this app for 10% off!</p>
        <button class="w-full bg-slate-50 text-slate-700 py-2 rounded-xl text-sm font-bold hover:bg-slate-100 transition mt-auto">View Details</button>
    </div>
</div>
{% endblock %}""",

    "templates/users/register.html": """{% extends 'base.html' %}
{% block content %}
<div class="max-w-md mx-auto bg-white p-8 rounded-3xl shadow-sm border border-slate-100 mt-10">
    <div class="text-center mb-8">
        <h2 class="text-2xl font-extrabold text-slate-900">Join your Mohalla</h2>
        <p class="text-sm text-slate-500 font-medium mt-2">Create an account to connect with neighbors</p>
    </div>
    <form method="post" action="{% url 'register' %}">
        {% csrf_token %}
        <div class="space-y-4">
            <div>
                <label class="block text-xs font-bold text-slate-700 mb-1">Username</label>
                <input type="text" name="username" class="w-full bg-slate-50 border border-slate-200 rounded-xl px-4 py-3 text-sm focus:outline-none focus:ring-2 focus:ring-primary/20 transition">
            </div>
            <div>
                <label class="block text-xs font-bold text-slate-700 mb-1">Email</label>
                <input type="email" name="email" class="w-full bg-slate-50 border border-slate-200 rounded-xl px-4 py-3 text-sm focus:outline-none focus:ring-2 focus:ring-primary/20 transition">
            </div>
            <div>
                <label class="block text-xs font-bold text-slate-700 mb-1">Password</label>
                <input type="password" name="password" class="w-full bg-slate-50 border border-slate-200 rounded-xl px-4 py-3 text-sm focus:outline-none focus:ring-2 focus:ring-primary/20 transition">
            </div>
            <button type="submit" class="w-full bg-gradient-to-r from-primary to-secondary text-white font-bold py-3 rounded-xl shadow-md hover:shadow-lg transition transform hover:-translate-y-0.5 mt-2">Sign Up</button>
        </div>
    </form>
    <p class="text-center text-sm font-medium text-slate-500 mt-6">Already have an account? <a href="{% url 'login' %}" class="text-primary font-bold hover:underline">Log in</a></p>
</div>
{% endblock %}""",

    "templates/users/profile.html": """{% extends 'base.html' %}
{% block content %}
<div class="bg-white rounded-3xl overflow-hidden border border-slate-100 shadow-sm">
    <div class="h-32 bg-gradient-to-r from-indigo-400 to-cyan-400"></div>
    <div class="px-6 pb-6 relative">
        <div class="w-24 h-24 rounded-full bg-white border-4 border-white shadow-sm -mt-12 mb-4 flex items-center justify-center text-3xl font-bold text-slate-300">
            {{ user.username|make_list|first|upper|default:"U" }}
        </div>
        <div class="flex justify-between items-start">
            <div>
                <h2 class="text-2xl font-extrabold text-slate-900">{{ user.username }}</h2>
                <p class="text-sm font-medium text-slate-500">{{ user.locality|default:"Add Locality" }}</p>
            </div>
            <button class="bg-slate-100 text-slate-700 px-4 py-2 rounded-full text-sm font-bold shadow-sm">Edit Profile</button>
        </div>
        <div class="mt-6">
            <h3 class="font-bold text-sm text-slate-900 mb-2">About</h3>
            <p class="text-sm text-slate-600 leading-relaxed">{{ user.bio|default:"No bio added yet." }}</p>
        </div>
    </div>
</div>
{% endblock %}""",

    "templates/core/chat.html": """{% extends 'base.html' %}
{% block content %}
<div class="bg-white rounded-3xl border border-slate-100 shadow-sm h-[600px] flex flex-col">
    <div class="p-4 border-b border-slate-100 flex items-center gap-3">
        <div class="w-10 h-10 rounded-full bg-indigo-100 text-indigo-600 flex items-center justify-center font-bold">N</div>
        <div>
            <h3 class="font-bold text-slate-900">Neighborhood Chat</h3>
            <p class="text-[10px] text-green-500 font-bold">Online</p>
        </div>
    </div>
    <div class="flex-1 p-4 overflow-y-auto bg-slate-50/50 space-y-4">
        <!-- Message -->
        <div class="flex gap-3">
            <div class="w-8 h-8 rounded-full bg-blue-100 shrink-0"></div>
            <div class="bg-white p-3 rounded-2xl rounded-tl-none shadow-sm border border-slate-100 max-w-[80%]">
                <p class="text-xs font-bold text-blue-600 mb-1">Rohan</p>
                <p class="text-sm text-slate-700">Hey everyone, the maintenance meeting is at 5 PM today in the clubhouse.</p>
                <p class="text-[9px] text-slate-400 mt-1 text-right">10:42 AM</p>
            </div>
        </div>
        
        <!-- My Message -->
        <div class="flex gap-3 justify-end">
            <div class="bg-primary text-white p-3 rounded-2xl rounded-tr-none shadow-sm max-w-[80%]">
                <p class="text-sm">Got it, thanks for the reminder! I'll be there.</p>
                <p class="text-[9px] text-primary-200 mt-1 text-right text-white/70">10:45 AM</p>
            </div>
            <div class="w-8 h-8 rounded-full bg-slate-200 shrink-0 border border-slate-300"></div>
        </div>
    </div>
    <div class="p-4 border-t border-slate-100 bg-white rounded-b-3xl">
        <div class="flex gap-2 items-center">
            <button class="text-slate-400 hover:text-slate-600"><i data-lucide="plus-circle"></i></button>
            <input type="text" placeholder="Type a message..." class="flex-1 bg-slate-50 border border-slate-100 rounded-full px-4 py-2 text-sm focus:outline-none focus:ring-2 focus:ring-primary/20">
            <button class="bg-primary text-white p-2 rounded-full shadow-sm"><i data-lucide="send" class="w-4 h-4"></i></button>
        </div>
    </div>
</div>
{% endblock %}"""
}

for path, content in files.items():
    full_path = os.path.join(r"d:\projects\loco", path)
    os.makedirs(os.path.dirname(full_path), exist_ok=True)
    with open(full_path, "w", encoding="utf-8") as f:
        f.write(content)
print("Finished setting up secondary templates")
