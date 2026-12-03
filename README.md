# Django-Project-Toy_Store
Site Link : https://peter.pythonanywhere.com

BACKEND:-
- Solved race condition.
- preventing open redirect attach in login and logout view by using django (url_has_allowed_host_and_scheme()) function.
- Solved n+1 problem.
- Optimize query by using select related.
- added login system.
- added user singup system.
- Used atomicity for operation rollback if code breaks in half way.
- cart system for anonymous user as well as login user.
- Integrated fully functional razorypay system .
- handled crytographic key sent by Razorpay for authentication.
- handled user logout system .
- handled next parameter in login system to redirect anonymous user once they login.
- Used pagination for per page reload inspired from amazon style ui.
- Used django form for data validation.
- wrote custom command line to automatically upload images from a folder.
- Used Django signal to merge anonymous cart once they login.
- practised by building using DRY principle.
- Used LocMemcache for repeated queried unchangeable data just for testing and learning caching in django , later transition to redis once in deployment mode.
- Used bulk_update function for update instead of hitting db each time for each row minimising time/latency .
- Using Case , When for product restock
- using session to store anonymous data

FRONTEND:-
- started with basic js,css and html.
- Used Html5 , internal js and internal Css.
- used fetch for asynchronous request.
- learned to send xmlhttp request to backend in order to perform operation automatically rather than user has to do it e.g when user scrolls and reach end of the page ,product will automatically load just like amazon and other ecommerce site do.
- though almost all css and js except html was ai generated but to some extent i try to understood how code the Ai has given me works , i mean i dint paste it blindly.
- fully responsive site.
- i was much interested as well as busy in buidling backend and designing system and logic but i didnt blindly copy pasted Ai code.
- solved request overlapping by queing the request
