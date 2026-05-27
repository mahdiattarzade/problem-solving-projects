tasks = [
    ("email_sync",   3, 2),
    ("db_backup",    5, 5),
    ("log_cleanup",  2, 1),
    ("email_sync",   3, 2),
    ("email_sync",   3, 2),
    ("db_backup",    5, 5),
    ("log_cleanup",  1, 1),
]

import heapq

notifications = [
    (2, "notify_user1"),
    (5, "notify_admin"),
    (3, "notify_user2"),
]

queue = []
for priority, note in notifications:
    heapq.heappush(queue, (-priority, note))



# ارسال نوتیفیکیشن‌ها به ترتیب اولویت
while queue:
   p, note = heapq.heappop(queue)
   print(f"ارسال: {note} (اولویت: {-p})")
