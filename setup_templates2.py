import os

base_html = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>LOCO - Stronger Together, Every Day</title>
    <script src="https://cdn.tailwindcss.com"></script>
    <script src="https://unpkg.com/lucide@latest"></script>
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
        body { font-family: 'Inter', sans-serif; background-color: #f8fafc; }
        .glass-nav {
            background: rgba(255, 255, 255, 0.85);
            backdrop-filter: blur(12px);
            -webkit-backdrop-filter: blur(12px);
            border-bottom: 1px solid rgba(255, 255, 255, 0.3);
        }
        .bottom-nav {
            background: rgba(255, 255, 255, 0.95);
            backdrop-filter: blur(10px);
            border-top: 1px solid #e2e8f0;
            padding-bottom: env(safe-area-inset-bottom);
        }
        .hide-scrollbar::-webkit-scrollbar { display: none; }
        .hide-scrollbar { -ms-overflow-style: none; scrollbar-width: none; }
    </style>
    <script>
        tailwind.config = {
            theme: {
                extend: {
                    colors: {
                        primary: '#f43f5e',
                        secondary: '#8b5cf6',
                    }
                }
            }
        }
    </script>
</head>
<body class="text-slate-800 pb-20 md:pb-0">

    <!-- Top Navigation -->
    <nav class="fixed top-0 w-full z-50 glass-nav shadow-sm">
        <div class="max-w-6xl mx-auto px-4 sm:px-6 lg:px-8">
            <div class="flex justify-between h-16 items-center">
                <div class="flex-shrink-0 flex items-center">
                    <a href="{% url 'home' %}" class="flex items-center gap-2">
                        <div class="bg-gradient-to-tr from-primary to-secondary p-1.5 rounded-xl shadow-sm transform transition hover:scale-105">
                            <i data-lucide="map-pin" class="text-white w-6 h-6"></i>
                        </div>
                        <span class="font-bold text-2xl tracking-tight text-slate-900">LOCO</span>
                    </a>
                </div>
                <!-- Desktop Nav -->
                <div class="hidden md:flex space-x-8 items-center bg-white/50 px-6 py-2 rounded-full border border-slate-100 shadow-sm">
                    <a href="{% url 'home' %}" class="text-slate-700 hover:text-primary font-semibold flex items-center gap-1.5 transition"><i data-lucide="home" class="w-4 h-4"></i> Feed</a>
                    <a href="{% url 'societies' %}" class="text-slate-700 hover:text-primary font-semibold flex items-center gap-1.5 transition"><i data-lucide="users" class="w-4 h-4"></i> Societies</a>
                    <a href="{% url 'alerts' %}" class="text-slate-700 hover:text-primary font-semibold flex items-center gap-1.5 transition"><i data-lucide="zap" class="w-4 h-4 text-red-500"></i> Alerts</a>
                </div>
                <div class="flex items-center gap-4">
                    {% if user.is_authenticated %}
                        <a href="{% url 'chat' %}" class="text-slate-600 hover:text-primary transition bg-slate-100 p-2 rounded-full"><i data-lucide="message-circle" class="w-5 h-5"></i></a>
                        <form action="{% url 'logout' %}" method="post" class="inline">
                            {% csrf_token %}
                            <button type="submit" class="text-xs text-slate-500 font-medium">Logout</button>
                        </form>
                    {% else %}
                        <a href="{% url 'login' %}" class="text-slate-700 font-bold text-sm">Log in</a>
                        <a href="{% url 'register' %}" class="bg-gradient-to-r from-primary to-secondary text-white px-5 py-2.5 rounded-full font-bold text-sm hover:shadow-lg transition transform hover:-translate-y-0.5">Join Locality</a>
                    {% endif %}
                </div>
            </div>
        </div>
    </nav>

    <!-- Main Content -->
    <main class="max-w-6xl mx-auto px-4 sm:px-6 lg:px-8 pt-24 min-h-screen">
        <div class="flex gap-8 justify-center">
            <!-- Left Sidebar (Desktop) -->
            <div class="hidden md:block w-64 flex-shrink-0">
                <div class="sticky top-24 space-y-2">
                    <!-- User Profile Snippet -->
                    {% if user.is_authenticated %}
                    <div class="bg-white rounded-3xl p-4 shadow-sm border border-slate-100 mb-6 flex items-center gap-3">
                        <div class="w-12 h-12 rounded-full bg-slate-200 flex items-center justify-center font-bold text-slate-500 text-xl">{{ user.username|make_list|first|upper }}</div>
                        <div>
                            <h3 class="font-bold text-sm text-slate-900">{{ user.username }}</h3>
                            <p class="text-xs text-slate-500">{{ user.locality|default:"Setup your locality" }}</p>
                        </div>
                    </div>
                    {% endif %}

                    <div class="bg-white rounded-3xl p-4 shadow-sm border border-slate-100">
                        <a href="{% url 'home' %}" class="flex items-center gap-3 p-3 rounded-2xl hover:bg-slate-50 text-slate-700 font-semibold transition"><i data-lucide="home" class="w-5 h-5 text-primary"></i> Home Feed</a>
                        <a href="{% url 'alerts' %}" class="flex items-center gap-3 p-3 rounded-2xl hover:bg-red-50 text-slate-700 font-semibold transition"><i data-lucide="zap" class="w-5 h-5 text-red-500"></i> Nearby Right Now</a>
                        <a href="{% url 'needs' %}" class="flex items-center gap-3 p-3 rounded-2xl hover:bg-orange-50 text-slate-700 font-semibold transition"><i data-lucide="clock" class="w-5 h-5 text-orange-500"></i> Need It Now</a>
                        <a href="{% url 'help' %}" class="flex items-center gap-3 p-3 rounded-2xl hover:bg-green-50 text-slate-700 font-semibold transition"><i data-lucide="shield-check" class="w-5 h-5 text-green-500"></i> Verified Help</a>
                        <hr class="my-2 border-slate-100">
                        <a href="{% url 'societies' %}" class="flex items-center gap-3 p-3 rounded-2xl hover:bg-slate-50 text-slate-700 font-semibold transition"><i data-lucide="building-2" class="w-5 h-5 text-secondary"></i> Societies</a>
                        <a href="{% url 'events' %}" class="flex items-center gap-3 p-3 rounded-2xl hover:bg-slate-50 text-slate-700 font-semibold transition"><i data-lucide="calendar" class="w-5 h-5 text-blue-500"></i> Events</a>
                        <a href="{% url 'businesses' %}" class="flex items-center gap-3 p-3 rounded-2xl hover:bg-slate-50 text-slate-700 font-semibold transition"><i data-lucide="store" class="w-5 h-5 text-amber-500"></i> Local Businesses</a>
                    </div>
                </div>
            </div>

            <!-- Content Area -->
            <div class="flex-1 max-w-xl w-full pb-10">
                {% block content %}{% endblock %}
            </div>

            <!-- Right Sidebar (Desktop) -->
            <div class="hidden lg:block w-72 flex-shrink-0">
                <div class="sticky top-24 space-y-6">
                    <div class="bg-white rounded-3xl p-5 shadow-sm border border-slate-100">
                        <h3 class="font-bold text-lg mb-4 text-slate-900">Trending Near You</h3>
                        <div class="space-y-5">
                            <div class="flex items-start gap-3">
                                <div class="w-10 h-10 rounded-full bg-blue-50 flex items-center justify-center shrink-0"><i data-lucide="trending-up" class="w-5 h-5 text-blue-500"></i></div>
                                <div>
                                    <p class="font-bold text-sm text-slate-800 leading-tight">Ganesh Utsav Planning</p>
                                    <p class="text-xs text-slate-500 mt-1">Skyline Towers • 150 talking</p>
                                </div>
                            </div>
                            <div class="flex items-start gap-3">
                                <div class="w-10 h-10 rounded-full bg-red-50 flex items-center justify-center shrink-0"><i data-lucide="alert-triangle" class="w-5 h-5 text-red-500"></i></div>
                                <div>
                                    <p class="font-bold text-sm text-slate-800 leading-tight">Water cut tomorrow</p>
                                    <p class="text-xs text-slate-500 mt-1">Nirmal Nagar • 89 talking</p>
                                </div>
                            </div>
                        </div>
                    </div>
                    <div class="bg-gradient-to-br from-primary to-secondary text-white rounded-3xl p-6 shadow-md relative overflow-hidden transform transition hover:scale-[1.02]">
                        <div class="relative z-10">
                            <h3 class="font-bold text-lg mb-2">Your Digital Mohalla</h3>
                            <p class="text-sm opacity-90 mb-5 leading-relaxed">Connect with verified neighbors, discover local events, and build a stronger community.</p>
                            <button class="bg-white text-slate-900 text-sm font-bold py-2.5 px-4 rounded-full w-full shadow-sm hover:shadow transition">Verify Address</button>
                        </div>
                        <i data-lucide="home" class="absolute -bottom-6 -right-6 w-40 h-40 opacity-10"></i>
                    </div>
                </div>
            </div>
        </div>
    </main>

    <!-- Bottom Mobile Navigation -->
    <div class="md:hidden fixed bottom-0 w-full bottom-nav z-50 flex justify-around items-center h-16 px-2 shadow-[0_-4px_6px_-1px_rgba(0,0,0,0.05)]">
        <a href="{% url 'home' %}" class="flex flex-col items-center justify-center w-full text-slate-400 hover:text-primary transition">
            <i data-lucide="home" class="w-6 h-6"></i>
            <span class="text-[10px] font-bold mt-1">Feed</span>
        </a>
        <a href="{% url 'alerts' %}" class="flex flex-col items-center justify-center w-full text-slate-400 hover:text-slate-900 transition">
            <i data-lucide="zap" class="w-6 h-6"></i>
            <span class="text-[10px] font-bold mt-1">Alerts</span>
        </a>
        <div class="flex flex-col items-center justify-center w-full relative -top-6">
            <button class="bg-gradient-to-tr from-primary to-secondary text-white p-3.5 rounded-full shadow-lg hover:shadow-xl transition transform hover:scale-105 active:scale-95">
                <i data-lucide="plus" class="w-6 h-6"></i>
            </button>
        </div>
        <a href="{% url 'needs' %}" class="flex flex-col items-center justify-center w-full text-slate-400 hover:text-slate-900 transition">
            <i data-lucide="clock" class="w-6 h-6"></i>
            <span class="text-[10px] font-bold mt-1">Needs</span>
        </a>
        <a href="{% url 'societies' %}" class="flex flex-col items-center justify-center w-full text-slate-400 hover:text-slate-900 transition">
            <i data-lucide="building-2" class="w-6 h-6"></i>
            <span class="text-[10px] font-bold mt-1">Society</span>
        </a>
    </div>

    <script>
        lucide.createIcons();
    </script>
</body>
</html>
"""

home_html = """{% extends 'base.html' %}

{% block content %}
<!-- Create Post -->
<div class="bg-white rounded-3xl p-4 shadow-sm border border-slate-100 mb-6">
    <div class="flex gap-4 items-start">
        <div class="w-12 h-12 rounded-full bg-gradient-to-br from-slate-100 to-slate-200 flex-shrink-0 flex items-center justify-center font-bold text-slate-500 border border-slate-200">
            {{ user.username|make_list|first|upper|default:"U" }}
        </div>
        <div class="flex-1">
            <input type="text" placeholder="What's happening in your neighborhood?" class="w-full bg-slate-50 border-none rounded-full py-3.5 px-5 text-slate-700 text-sm focus:outline-none focus:ring-2 focus:ring-primary/20 transition placeholder-slate-400">
            <div class="flex justify-between items-center mt-3 px-1">
                <div class="flex gap-4 text-slate-500">
                    <button class="hover:text-primary transition flex items-center gap-1.5 text-xs font-bold"><i data-lucide="image" class="w-4 h-4 text-green-500"></i> Photo</button>
                    <button class="hover:text-primary transition flex items-center gap-1.5 text-xs font-bold"><i data-lucide="bar-chart-2" class="w-4 h-4 text-blue-500"></i> Poll</button>
                    <button class="hover:text-red-500 transition flex items-center gap-1.5 text-xs font-bold"><i data-lucide="zap" class="w-4 h-4 text-red-500"></i> Alert</button>
                </div>
                <button class="bg-slate-900 text-white px-5 py-1.5 rounded-full text-sm font-bold shadow-sm hover:bg-slate-800 transition">Post</button>
            </div>
        </div>
    </div>
</div>

<!-- Nearby Highlights (Stories style) -->
<div class="mb-8">
    <div class="flex items-center justify-between mb-3 px-1">
        <h3 class="font-bold text-slate-900 text-sm flex items-center gap-1.5"><i data-lucide="radio" class="w-4 h-4 text-red-500 animate-pulse"></i> Nearby Right Now</h3>
        <a href="{% url 'alerts' %}" class="text-xs text-primary font-bold hover:underline">View all</a>
    </div>
    <div class="flex gap-3 overflow-x-auto hide-scrollbar pb-2 snap-x">
        <div class="snap-start flex-shrink-0 w-28 h-40 rounded-2xl bg-gradient-to-b from-red-50 to-white border border-red-100 p-3 flex flex-col justify-center items-center cursor-pointer hover:shadow-md transition">
            <div class="w-10 h-10 bg-white rounded-full flex items-center justify-center shadow-sm mb-2 border border-red-50">
                <i data-lucide="plus" class="text-red-500 w-5 h-5"></i>
            </div>
            <p class="text-[11px] font-bold text-center text-red-600">Post Alert</p>
        </div>
        
        <div class="snap-start flex-shrink-0 w-32 h-40 rounded-2xl bg-white border border-slate-100 shadow-sm p-3 relative overflow-hidden flex flex-col cursor-pointer hover:shadow-md transition">
            <div class="absolute top-2 left-2 w-2 h-2 bg-red-500 rounded-full animate-ping"></div>
            <div class="absolute top-2 left-2 w-2 h-2 bg-red-500 rounded-full"></div>
            <div class="mt-3 mb-auto">
                <div class="w-8 h-8 rounded-full bg-orange-50 flex items-center justify-center mb-2"><i data-lucide="car" class="w-4 h-4 text-orange-500"></i></div>
                <h4 class="text-xs font-extrabold leading-tight text-slate-900">Traffic Jam</h4>
                <p class="text-[10px] text-slate-500 leading-tight mt-1 font-medium">Linking Road</p>
            </div>
            <p class="text-[9px] text-slate-400 font-bold">10 mins ago</p>
        </div>

        <div class="snap-start flex-shrink-0 w-32 h-40 rounded-2xl bg-white border border-slate-100 shadow-sm p-3 relative overflow-hidden flex flex-col cursor-pointer hover:shadow-md transition">
            <div class="mt-3 mb-auto">
                <div class="w-8 h-8 rounded-full bg-blue-50 flex items-center justify-center mb-2"><i data-lucide="droplet" class="w-4 h-4 text-blue-500"></i></div>
                <h4 class="text-xs font-extrabold leading-tight text-slate-900">No Water</h4>
                <p class="text-[10px] text-slate-500 leading-tight mt-1 font-medium">Sector 4</p>
            </div>
            <p class="text-[9px] text-slate-400 font-bold">1 hr ago</p>
        </div>
    </div>
</div>

<!-- Need It Now Banner -->
<div class="bg-gradient-to-r from-orange-50 to-amber-50 border border-orange-100/50 rounded-3xl p-4 mb-8 flex items-center justify-between cursor-pointer hover:shadow-md transition shadow-sm transform hover:-translate-y-0.5">
    <div class="flex items-center gap-4">
        <div class="bg-white p-3 rounded-2xl shadow-sm text-orange-500">
            <i data-lucide="clock" class="w-6 h-6"></i>
        </div>
        <div>
            <h3 class="font-extrabold text-slate-900 text-sm">Need a drill machine for 2 hours!</h3>
            <p class="text-[11px] font-medium text-slate-500 mt-0.5">Requested by Rahul • 200m away</p>
        </div>
    </div>
    <button class="bg-orange-500 text-white px-4 py-2 rounded-full text-xs font-bold shadow-sm hover:bg-orange-600">Help</button>
</div>

<!-- Feed -->
<div class="space-y-5">
    {% for post in posts %}
        <div class="bg-white rounded-3xl p-5 shadow-sm border border-slate-100 transition hover:shadow-md">
            <div class="flex justify-between items-start mb-4">
                <div class="flex gap-3 items-center">
                    <div class="w-10 h-10 rounded-full bg-slate-200 flex items-center justify-center font-bold text-slate-500">{{ post.author.username|make_list|first|upper }}</div>
                    <div>
                        <h4 class="font-bold text-sm text-slate-900 flex items-center gap-1.5">{{ post.author.username }} <i data-lucide="badge-check" class="w-4 h-4 text-blue-500 fill-blue-50"></i></h4>
                        <p class="text-[11px] font-medium text-slate-500">{{ post.author.society_name|default:"Nearby" }} • {{ post.created_at|timesince }} ago</p>
                    </div>
                </div>
                <button class="text-slate-400 hover:text-slate-600"><i data-lucide="more-horizontal" class="w-5 h-5"></i></button>
            </div>
            <p class="text-slate-800 text-sm leading-relaxed mb-4">
                {{ post.content }}
            </p>
            {% if post.image %}
                <img src="{{ post.image.url }}" class="rounded-2xl mb-4 w-full object-cover max-h-96 border border-slate-100">
            {% endif %}
            <div class="flex items-center gap-6 text-slate-500 border-t border-slate-50 pt-4 mt-2">
                <button class="flex items-center gap-1.5 hover:text-primary transition font-bold text-xs"><i data-lucide="heart" class="w-5 h-5"></i> {{ post.likes.count }}</button>
                <button class="flex items-center gap-1.5 hover:text-secondary transition font-bold text-xs"><i data-lucide="message-circle" class="w-5 h-5"></i> Reply</button>
                <button class="flex items-center gap-1.5 hover:text-blue-500 transition ml-auto font-bold text-xs"><i data-lucide="share-2" class="w-5 h-5"></i></button>
            </div>
        </div>
    {% empty %}
        <div class="bg-white rounded-3xl p-5 shadow-sm border border-slate-100 transition hover:shadow-md">
            <div class="flex justify-between items-start mb-4">
                <div class="flex gap-3 items-center">
                    <div class="w-10 h-10 rounded-full bg-green-100 flex items-center justify-center text-green-600 font-bold">A</div>
                    <div>
                        <h4 class="font-bold text-sm text-slate-900 flex items-center gap-1.5">Ayesha Khan <i data-lucide="badge-check" class="w-4 h-4 text-blue-500 fill-blue-50"></i></h4>
                        <p class="text-[11px] font-medium text-slate-500">Nirmal Nagar • 2 hours ago</p>
                    </div>
                </div>
            </div>
            <p class="text-slate-800 text-sm leading-relaxed mb-4">
                Does anyone know a good plumber nearby? My kitchen sink is leaking and I need someone urgently! 🚰
            </p>
            <div class="flex items-center gap-6 text-slate-500 border-t border-slate-50 pt-4 mt-2">
                <button class="flex items-center gap-1.5 hover:text-primary transition font-bold text-xs"><i data-lucide="heart" class="w-5 h-5"></i> 12</button>
                <button class="flex items-center gap-1.5 hover:text-secondary transition text-secondary font-bold text-xs"><i data-lucide="message-circle" class="w-5 h-5"></i> 4 Comments</button>
            </div>
        </div>
        
        <div class="bg-white rounded-3xl p-5 shadow-sm border border-slate-100 transition hover:shadow-md">
            <div class="flex justify-between items-start mb-4">
                <div class="flex gap-3 items-center">
                    <div class="w-10 h-10 rounded-full bg-blue-100 flex items-center justify-center text-blue-600 font-bold">R</div>
                    <div>
                        <h4 class="font-bold text-sm text-slate-900 flex items-center gap-1.5">Rohan Sharma <i data-lucide="badge-check" class="w-4 h-4 text-blue-500 fill-blue-50"></i></h4>
                        <p class="text-[11px] font-medium text-slate-500">Green Valley • 5 hours ago</p>
                    </div>
                </div>
            </div>
            <p class="text-slate-800 text-sm leading-relaxed mb-4">
                Just spotted this beautiful sunset from the terrace today. Have a great weekend everyone! 🌅
            </p>
            <div class="h-48 bg-gradient-to-tr from-orange-400 to-pink-500 rounded-2xl mb-4"></div>
            <div class="flex items-center gap-6 text-slate-500 border-t border-slate-50 pt-4 mt-2">
                <button class="flex items-center gap-1.5 hover:text-primary transition font-bold text-xs text-primary"><i data-lucide="heart" class="w-5 h-5 fill-primary"></i> 45</button>
                <button class="flex items-center gap-1.5 hover:text-secondary transition font-bold text-xs"><i data-lucide="message-circle" class="w-5 h-5"></i> 2 Comments</button>
            </div>
        </div>
    {% endfor %}
</div>
{% endblock %}
"""

files = {
    "templates/base.html": base_html,
    "templates/core/home.html": home_html,
    "templates/core/societies.html": """{% extends 'base.html' %}
{% block content %}
<div class="flex justify-between items-center mb-6">
    <h2 class="text-2xl font-extrabold text-slate-900">Societies</h2>
    <button class="bg-slate-900 text-white px-5 py-2 rounded-full text-sm font-bold shadow-sm">Create</button>
</div>
<div class="grid gap-4">
    <div class="bg-white p-5 rounded-3xl border border-slate-100 shadow-sm flex gap-4 items-center cursor-pointer hover:shadow-md transition">
        <div class="w-16 h-16 rounded-2xl bg-gradient-to-br from-indigo-500 to-purple-600 flex items-center justify-center text-white shadow-inner shrink-0">
            <i data-lucide="building-2" class="w-8 h-8"></i>
        </div>
        <div class="flex-1">
            <h3 class="font-bold text-lg text-slate-900">Nirmal Nagar Residents</h3>
            <p class="text-xs font-medium text-slate-500 mt-0.5">Bandra West • 240 members</p>
        </div>
        <button class="bg-slate-100 text-slate-700 px-4 py-2 rounded-full text-sm font-bold hover:bg-slate-200">Join</button>
    </div>
    
    <div class="bg-white p-5 rounded-3xl border border-slate-100 shadow-sm flex gap-4 items-center cursor-pointer hover:shadow-md transition">
        <div class="w-16 h-16 rounded-2xl bg-gradient-to-br from-emerald-400 to-teal-500 flex items-center justify-center text-white shadow-inner shrink-0">
            <i data-lucide="trees" class="w-8 h-8"></i>
        </div>
        <div class="flex-1">
            <h3 class="font-bold text-lg text-slate-900">Green Valley Society</h3>
            <p class="text-xs font-medium text-slate-500 mt-0.5">Andheri East • 120 members</p>
        </div>
        <button class="bg-primary text-white px-4 py-2 rounded-full text-sm font-bold shadow-sm hover:bg-rose-600">Joined</button>
    </div>
</div>
{% endblock %}
""",
    "templates/users/login.html": """{% extends 'base.html' %}
{% block content %}
<div class="max-w-md mx-auto bg-white p-8 rounded-3xl shadow-sm border border-slate-100 mt-10">
    <div class="text-center mb-8">
        <div class="w-16 h-16 bg-gradient-to-tr from-primary to-secondary rounded-2xl mx-auto flex items-center justify-center mb-4 shadow-md">
            <i data-lucide="map-pin" class="text-white w-8 h-8"></i>
        </div>
        <h2 class="text-2xl font-extrabold text-slate-900">Welcome back to LOCO</h2>
        <p class="text-sm text-slate-500 font-medium mt-2">Connect with your neighborhood</p>
    </div>
    <form method="post" action="{% url 'login' %}">
        {% csrf_token %}
        <div class="space-y-4">
            <div>
                <label class="block text-xs font-bold text-slate-700 mb-1">Username</label>
                <input type="text" name="username" class="w-full bg-slate-50 border border-slate-200 rounded-xl px-4 py-3 text-sm focus:outline-none focus:ring-2 focus:ring-primary/20 transition">
            </div>
            <div>
                <label class="block text-xs font-bold text-slate-700 mb-1">Password</label>
                <input type="password" name="password" class="w-full bg-slate-50 border border-slate-200 rounded-xl px-4 py-3 text-sm focus:outline-none focus:ring-2 focus:ring-primary/20 transition">
            </div>
            <button type="submit" class="w-full bg-slate-900 text-white font-bold py-3 rounded-xl shadow-md hover:bg-slate-800 transition mt-2">Log In</button>
        </div>
    </form>
    <p class="text-center text-sm font-medium text-slate-500 mt-6">Don't have an account? <a href="{% url 'register' %}" class="text-primary font-bold hover:underline">Sign up</a></p>
</div>
{% endblock %}
"""
}

for path, content in files.items():
    full_path = os.path.join(r"d:\projects\loco", path)
    os.makedirs(os.path.dirname(full_path), exist_ok=True)
    with open(full_path, "w", encoding="utf-8") as f:
        f.write(content)

print("Templates written successfully!")
