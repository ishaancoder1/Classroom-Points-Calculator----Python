t1 = int(input("Team 1 points: "))
t2 = int(input("Team 2 points: "))
t3 = int(input("Team 3 points: "))
t4 = int(input("Team 4 points: "))
t5 = int(input("Team 5 points: "))

AvPts = (t1+t2+t3+t4+t5)/5
print("Average Amount of Points: ", AvPts)

stars_per_point = 2
total_stars = AvPts*stars_per_point

print("\nYou get 2 stars for every point")
print(f"Total Reward Stars: {total_stars}")

stars_per_box = 25

Amount_Of_Boxes = total_stars//stars_per_box

leftover_stars = total_stars%stars_per_box

print(f"We need {Amount_Of_Boxes} box(es)")
print(f"There are {leftover_stars} leftover stars")

last_week_score = 20

print(f"\nThis is last weeks score: {last_week_score}")

if last_week_score>AvPts:
    print("We got a lower score this week, work harder to improve for next week!")
elif last_week_score==AvPts:
    print("Nice job keeping up, but next time improve!")
elif last_week_score<AvPts:
    print("Nice job, we have improved since last week!")
elif last_week_score >= AvPts:
    print("This weeks score is greater than or equal to last weeks score")
else:
    print("There was an error in the code")

#bonus and lost points
bonus_pts_t1 = int(input("How many bonus points does team 1 get?"))
lost_pts_t1 = int(input("How many points did team 1 lose for missing tasks?"))
final_t1_pts = t1+bonus_pts_t1-lost_pts_t1

bonus_pts_t2 = int(input("How many bonus points does team 2 get?"))
lost_pts_t2 = int(input("How many points did team 2 lose for missing tasks?"))
final_t2_pts = t2+bonus_pts_t2-lost_pts_t2

bonus_pts_t3 = int(input("How many bonus points does team 3 get?"))
lost_pts_t3 = int(input("How many points did team 3 lose for missing tasks?"))
final_t3_pts = t3+bonus_pts_t3-lost_pts_t3

bonus_pts_t4 = int(input("How many bonus points does team 4 get?"))
lost_pts_t4 = int(input("How many points did team 4 lose for missing tasks?"))
final_t4_pts = t4+bonus_pts_t4-lost_pts_t4

bonus_pts_t5 = int(input("How many bonus points does team 5 get?"))
lost_pts_t5 = int(input("How many points did team 5 lose for missing tasks?"))
final_t5_pts = t5+bonus_pts_t5-lost_pts_t5

print(f"The final amount of points for team 1 including bonus points and points lost are {final_t1_pts}")
print(f"The final amount of points for team 2 including bonus points and points lost are {final_t2_pts}")
print(f"The final amount of points for team 3 including bonus points and points lost are {final_t3_pts}")
print(f"The final amount of points for team 4 including bonus points and points lost are {final_t4_pts}")
print(f"The final amount of points for team 5 including bonus points and points lost are {final_t5_pts}")
print(f"The final average amount of points including bonus points and points lost are {(final_t1_pts+final_t2_pts+final_t3_pts+final_t4_pts+final_t5_pts)//5}")