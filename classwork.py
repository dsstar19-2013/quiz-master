import pgzrun
WIDTH = 970
HEIGHT = 750
TITLE = "Quiz Master"
answer_boxes = ['Answer_box_1','Answer_box_2','Answer_box_3','Answer_box_4']
marquee_message = ""
time_left = 10


marquee_box = Rect(0,0,880,80)
question_box = Rect(0,0,650,150)
timer_box = Rect(0,0,150,150)
Answer_box_1= Rect(0,0,300,150)
Answer_box_2= Rect(0,0,300,150)
Answer_box_3= Rect(0,0,300,150)
Answer_box_4= Rect(0,0,300,150)
Skip_box = Rect(0,0,150,330)

marquee_box.move_ip(0,0)
question_box.move_ip(20,100)
timer_box.move_ip(700,100)
Answer_box_1.move_ip(20,270)
Answer_box_2.move_ip(20,450)
Answer_box_3.move_ip(370,270)
Answer_box_4.move_ip(370,450)

def draw():
    global marquee_message
    screen.clear()
    screen.fill(color="black")
    screen.draw.filled_rect(marquee_box,"black")
    screen.draw.filled_rect(question_box, "navy blue")
    screen.draw.filled_rect(timer_box,"navy blue")
    screen.draw.filled_rect(Skip_box, "dark green")

    for answer_box in answer_boxes:
        screen.draw.filled_rect(answer_box, "dark orange")
    marquee_message = "Welcome To Quiz Master..."
    marquee_message = marquee_message + f" Q: {question_index} of {question_count}"
    screen.draw.textbox(marquee_message, marquee_box, color = "white")
    screen.draw.textbox (str(time_left), timer_box, color="white", shadow = (0.5,0.5),scolor = "dim grey")
    screen.draw.textbox ("Skip", skip_box, color="black", angle = 90)
    

    

























pgzrun.go()
