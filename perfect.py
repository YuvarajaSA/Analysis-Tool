# app.py
import streamlit as st
import plotly.graph_objects as go
import numpy as np
import pandas as pd
from streamlit_plotly_events import plotly_events
import io
import plotly.express as px
import copy
# import requests
# import datetime
# from geopy.geocoders import Nominatim
# from timezonefinderL import TimezoneFinder
import math
# from datetime import datetime

# ------------------------------
# Multi-page setup
# ------------------------------
PAGES = ["Match Setup", "Wagon Wheel","Analysis"
,"Pitch-Map"]
page = st.sidebar.radio("Select Page", PAGES)



# ------------------------------
# Page 1: Match & Player Setup
# ------------------------------
# if page == "Match Setup":


#     st.title("🏏 Match & Player Setup")
    
#     # --- Match Info ---
#     st.subheader("Match Info")
#     team_1=st.text_input("Team 1")
#     team_2=st.text_input("Team 2")
#     Toss=st.selectbox("Toss",['Head','Tail'])
#     toss_won_by=st.text_input("Toss won by Team name")
#     toss_decision = st.selectbox("Toss Decision", ["Bat", "Bowl"])
#     # batting_team = st.text_input("Batting Team")
#     # bowling_team = st.text_input("Bowling Team")
#     series_name = st.text_input("Series Name")
#     match_number = st.text_input("Match Number")
#     # 🏟️ Stadium + Location
#     stadium_name = st.text_input("Stadium Name")
#     location = st.text_input("Location")
#     country = st.text_input("Country")
    
#     match_date = st.date_input("Match Date")
#     match_start_time = st.time_input("Match Start Time (local)")
#     umpire = st.text_input("On-field Umpire")
#     leg_umpire = st.text_input("Leg Umpire")
#     third_umpire = st.text_input("3rd Umpire")
#     match_referee = st.text_input("Match Referee")
#     Format=st.selectbox("Match format",["ODI","Test","T20I","List-A","First-Class","T20"])

    

#     # Determine batting and bowling teams for Innings 1
#     if toss_won_by and toss_decision:
#         if toss_won_by == team_1:
#             if toss_decision.lower() == "bat":
#                 batting_team = team_1
#                 bowling_team = team_2
#             else:
#                 batting_team = team_2
#                 bowling_team = team_1
#         elif toss_won_by == team_2:
#             if toss_decision.lower() == "bat":
#                 batting_team = team_2
#                 bowling_team = team_1
#             else:
#                 batting_team = team_1
#                 bowling_team = team_2
#         else:
#             batting_team = ""
#             bowling_team = ""
#     else:
#         batting_team = ""
#         bowling_team = ""
#     st.write(f"🏏 1st Innings Batting Team: {batting_team}")
#     st.write(f"🏏 1st Innings Bowling Team: {bowling_team}")
    
#     style_to_type = {
#     "OB": "Spin",   # Off-break
#     "LB": "Spin",   # Leg-break
#     "SLA": "Spin",  # Slow Left-arm orthodox
#     "RM": "Pace",   # Right-arm Medium
#     "RMF": "Pace",  # Right-arm Medium Fast
#     "RFM": "Pace",  # Right-arm Fast Medium
#     "LM": "Pace",   # Left-arm Medium
#     "LMF": "Pace",  # Left-arm Medium Fast
#     "LFM": "Pace",  # Left-arm Fast Medium
#     "None": "None"
# }

#     st.markdown("### Team 1 Squad")
#     team1_squad = []
#     num_team1_players = st.number_input(f"Number of players for {team_1}", min_value=1, max_value=11, value=1, key="num_team1")
#     for i in range(num_team1_players):
#         name = st.text_input(f"{team_1} Player {i+1} Name", key=f"team1_{i}_name")
#         type_ = st.selectbox(f"{team_1} Player {i+1} Batting Type (R/L)", ["R","L"], key=f"team1_{i}_type")
#         role = st.selectbox(f"{team_1} Player {i+1} Role", ["Batter","Wicket-Keeper","Captain","Vice-Captain","All-Rounder","Bowler"], key=f"team1_{i}_role")
#         # style = st.selectbox(f"{team_1} Player {i+1} Bowling Style (OB,LB,SLA,RM,RMF,RFM,LM,LMF,LFM,None)", 
#         #                     ["None","OB","LB","SLA","RM","RMF","RFM","LM","LMF","LFM"], key=f"team1_{i}_style")
#         # pace_spin = st.selectbox(f"{team_1} Player {i+1} Pace/Spin", ["None","Pace","Spin"], key=f"team1_{i}_pace_spin")
#         style = st.selectbox(
#         f"{team_1} Player {i+1} Bowling Style",
#         ["None", "OB", "LB", "SLA", "RM", "RMF", "RFM", "LM", "LMF", "LFM"],
#         key=f"team1_{i}_style")
    

#         # Auto-detect Pace/Spin
#         pace_spin = style_to_type.get(style, "None")
#         st.write(f"➡️ Pace/Spin: **{pace_spin}**")
#         # Show inline result
#         # st.markdown(f"**Selected:** {style}  |  **Type:** {pace_spin}")
#         team1_squad.append({"name": name, "type": type_, "role": role, "style": style, "pace_spin": pace_spin})

#     st.markdown("### Team 2 Squad")
#     team2_squad = []
#     num_team2_players = st.number_input(f"Number of players for {team_2}", min_value=1, max_value=11, value=1, key="num_team2")
#     for i in range(num_team2_players):
#         name = st.text_input(f"{team_2} Player {i+1} Name", key=f"team2_{i}_name")
#         type_ = st.selectbox(f"{team_2} Player {i+1} Batting Type (R/L)", ["R","L"], key=f"team2_{i}_type")
#         role = st.selectbox(f"{team_2} Player {i+1} Role", ["Batter","Wicket-Keeper","Captain","Vice-Captain","All-Rounder","Bowler"], key=f"team2_{i}_role")
#         style = st.selectbox(f"{team_2} Player {i+1} Bowling Style (OB,LB,SLA,RM,RMF,RFM,LM,LMF,LFM,None)", 
#                             ["None","OB","LB","SLA","RM","RMF","RFM","LM","LMF","LFM"], key=f"team2_{i}_style")
#         pace_spin = style_to_type.get(style, "None")
#         st.write(f"➡️ Pace/Spin: **{pace_spin}**")
#         # pace_spin = st.selectbox(f"{team_2} Player {i+1} Pace/Spin", ["None","Pace","Spin"], key=f"team2_{i}_pace_spin")
#         team2_squad.append({"name": name, "type": type_, "role": role, "style": style, "pace_spin": pace_spin})
       
#     # import requests
    

#     # --- Save Info ---
#     if st.button("Save Match & Player Info",key="save_squad"):
#         st.session_state.match_info = {
#             "team_1":team_1,
#             "team_2":team_2,
#             "batting_team": batting_team,
#             "bowling_team": bowling_team,
#             "series_name": series_name,
#             "match_number": match_number,
#             "location": location,
#             "match_date": str(match_date),
#             "umpire": umpire,
#             "leg_umpire": leg_umpire,
#             "third_umpire": third_umpire,
#             "match_referee": match_referee,
#             "Toss":Toss,
#             "Toss_won_by":toss_won_by,
#             "Toss_decision":toss_decision,
#             "Format":Format
#         }
#          # Assign squads correctly
#         if batting_team == team_1:
#             batting_squad = team1_squad
#             bowling_squad = team2_squad
#         else:
#             batting_squad = team2_squad
#             bowling_squad = team1_squad
#         st.session_state.squads = {"batting": batting_squad, "bowling": bowling_squad}
#         st.success("✅ Match and Player Info Saved! You can go to 'Wagon Wheel' page now.")



# ------------------------------
# Page 2: Wagon Wheel / Ball-by-Ball Tracker
# ------------------------------
if page == "Wagon Wheel":
    st.title("🏏 Wagon Wheel Tracker")

    if "match_info" not in st.session_state or "squads" not in st.session_state:
        st.warning("Please complete 'Match Setup' page first.")
    else:
        # --- Select Batsman & Bowler ---
        batting_names = [p["name"] for p in st.session_state.squads["batting"]]
        bowling_names = [p["name"] for p in st.session_state.squads["bowling"]]
        
        if "batting_positions" not in st.session_state:
            st.session_state.batting_positions = {}
            st.session_state.next_position = 1
        
        


        batsman = st.selectbox("Select Batsman", batting_names)
        

        # --- Non-Striker logic ---
        if len(batting_names) <= 1:
            Non_Striker = "None"
            st.text("🤝 Non-Striker: None (only one player in team)")
        else:
            valid_non_strikers = [p for p in batting_names if p != batsman]
            Non_Striker = st.selectbox("🤝 Non-Striker", ["None"] + valid_non_strikers, key="non_striker")


        bowler = st.selectbox("Select Bowler", bowling_names)
        
        # Auto-fill types
        batsman_type = next(p["type"] for p in st.session_state.squads["batting"] if p["name"]==batsman)
        bowler_info = next(p for p in st.session_state.squads["bowling"] if p["name"]==bowler)
        
        bowler_type = bowler_info["type"]
        bowler_style = bowler_info["style"]
        bowler_pace_spin = bowler_info["pace_spin"]
        # --- Assign batting position if not already assigned ---
        def assign_position(player):
            if player != "None" and player not in st.session_state.batting_positions:
                st.session_state.batting_positions[player] = st.session_state.next_position
                st.session_state.next_position += 1



        st.write(f"Batsman Type: {batsman_type}")
        st.write(f"Bowler Type: {bowler_type}, {bowler_style}, {bowler_pace_spin}")
        
        

        innings = st.radio("Select Innings", ["Innings 1", "Innings 2"])
        # --- Initialize Wagon Wheel Data ---
        if "shots" not in st.session_state:
            st.session_state.shots = pd.DataFrame(columns=[
                "Match-No.","Match Date","Location","Series","Innings",
                "batsman","batsman_type","bowler",
                "bowler_type","bowler_style","pace_spin"
                ,"bowling_from", "bowling_end","batsman_pos_x", "batsman_pos_y",
                "shot_x","shot_y","ball_type"
                ,"Batting Team","Bowling Team",
                "runs_off_bat","extras","team_runs",
                "over","Over No.","ball","score","wickets","dismissal","Non-Striker",
                "Toss","Toss won by","Toss Decision",
                "On-Field Umpire","Leg-Umpire","3rd Umpire","Match Referee","Format","Wagon-Wheel "
            ])
        
        format_rules = {
            "T20": {"overs": 20, "innings": 2, "follow_on": False},
            "ODI": {"overs": 50, "innings": 2, "follow_on": False},
            "Test": {"overs": None, "innings": 4, "follow_on": True},
            "First-Class": {"overs": None, "innings": 4, "follow_on": True},
            "List-A": {"overs": 50, "innings": 2, "follow_on": False}
        }
        # rules = format_rules[Format]   # Format selected in Match Setup
        if "redo_stack" not in st.session_state:
            st.session_state.redo_stack = []    

        if "current_ball" not in st.session_state:
            st.session_state.current_ball = 1
        if "current_over" not in st.session_state:
            st.session_state.current_over = 0
        if "runs" not in st.session_state:
            st.session_state.runs = 0
        if "wickets" not in st.session_state:
            st.session_state.wickets = 0
        
        
        # ------------------------------
        # Create Figure
        # ------------------------------
        batsman_pos = (0, 9.14)
        theta = np.linspace(0, 2*np.pi, 400)
        boundary_radius = 40
        circle30_radius = 27.43

        boundary_x = boundary_radius * np.sin(theta)
        boundary_y = boundary_radius * np.cos(theta)

        circle30_x = circle30_radius * np.sin(theta)
        circle30_y = circle30_radius * np.cos(theta)

        # Close circles
        boundary_x = np.append(boundary_x, boundary_x[0])
        boundary_y = np.append(boundary_y, boundary_y[0])
        circle30_x = np.append(circle30_x, circle30_x[0])
        circle30_y = np.append(circle30_y, circle30_y[0])
        
    
        zones_range = {
            "Third Man": (325, 360),   # behind square on off
            "Point": (270, 325),       # off-side square
            "Cover": (225, 270),       # off-side in front
            "Long Off": (180, 225),    # straight off-side
            "Long On": (135, 180),     # straight leg-side
            "Midwicket": (90, 135),    # leg-side in front
            "Square Leg": (35, 90),    # leg-side square
            "Fine Leg": (0, 35)        # behind square leg
        }
    

        def mirror_zones_ranges(zones_left):
            zones_right = {}
            for zone, (start, end) in zones_left.items():
                start_r = (360 - end) % 360
                end_r = (360 - start) % 360
                zones_right[zone] = (start_r, end_r)
            return zones_right

        def get_wagon_angle(batsman_pos, click_x, click_y):
            
            dx = click_x - batsman_pos[0]
            dy = click_y - batsman_pos[1]   # positive towards bowler
            angle_rad = math.atan2(dy, dx)
            angle_deg = (math.degrees(angle_rad) + 180) % 360

            # if batsman_type == "R":
            #     angle_deg = (360 + angle_deg) % 360

            return angle_deg

        def get_zone_from_ranges(angle_deg, zones_ranges):
            
            angle = angle_deg % 360
            for zone, (start, end) in zones_ranges.items():
                # normalize start/end to [0,360)
                s = start % 360
                e = end % 360
                if s < e:
                    if s <= angle < e:
                        return zone
                else:
                    # wrap-around, e.g. (330, 30)
                    if angle >= s or angle < e:
                        return zone
            return "Unknown"

        
        def build_base_figure():
            fig = go.Figure()

            # # Choose the active zones based on batsman handedness
            # if batsman_type == "R":
            #     zones_ranges = mirror_zones_ranges(zones_ranges_left)
            # else:
            #     zones_ranges = zones_ranges_left

            
            # Boundary
            fig.add_trace(go.Scatter(
                x=boundary_x, y=boundary_y,
                mode="lines", line=dict(color="green", width=2, dash="dash"), name="Boundary"
            ))
            # 30-yard circle
            fig.add_trace(go.Scatter(
                x=circle30_x, y=circle30_y,fill="toself",
                mode="none", line=dict(color="blue", width=2), name="30-yard Circle",fillcolor="#d9f0a3"
            ))
            # Pitch
            fig.add_shape(type="rect", x0=-1.22, y0=-10, x1=1.22, y1=10,
                        line=dict(color="brown"), fillcolor="brown", opacity=0.4)
            # Creases
            fig.add_trace(go.Scatter(x=[-2, 2], y=[9.14, 9.14], mode="lines",
                                    line=dict(color="black", width=2), name="Crease"))
            fig.add_trace(go.Scatter(x=[-2,2], y=[-9.14,-9.14], mode="lines",
                                    line=dict(color="black", width=2), showlegend=False))
            # Batsman
            fig.add_trace(go.Scatter(x=[batsman_pos[0]], y=[batsman_pos[1]],
                                    mode="markers", marker=dict(size=12, color="red"), name="Batsman"))
            # Invisible dense grid (to capture clicks anywhere)
            
            grid_x, grid_y = np.meshgrid(np.linspace(-45, 45, 100), np.linspace(-45, 45, 100))
            fig.add_trace(go.Scatter(
                x=grid_x.flatten(), y=grid_y.flatten(),
                mode="markers",
                marker=dict(size=1, opacity=0),
                name="ClickCapture",
            
                showlegend=False
            ))

            text_layer_radius = boundary_radius + 5
            theta_1 = np.linspace(0, 2*np.pi, 400)
            text_layer_x = text_layer_radius * np.sin(theta_1)
            text_layer_y = text_layer_radius * np.cos(theta_1)
            fig.add_trace(go.Scatter(
                x=text_layer_x, y=text_layer_y,
                mode="lines",
                line=dict(color="lightgrey", width=1, dash="dot"),
                name="Text Layer",
                showlegend=False
            ))


            
            for zone, (start_deg, end_deg) in zones_range.items():
    # compute midpoint properly accounting for wrap-around
    # convert both to 0..360
                s = start_deg % 360
                e = end_deg % 360
                if s < e:
                    mid_deg = (s + e) / 2
                else:
                    # e.g. s=330,e=30 -> midpoint should be (330 + (30+360)) / 2 mod 360
                    mid_deg = ((s + (e + 360)) / 2) % 360

                angle_rad = np.radians(mid_deg)
                label_x = text_layer_radius * np.sin(angle_rad)
                label_y = text_layer_radius * np.cos(angle_rad)

                fig.add_trace(go.Scatter(
                    x=[label_x], y=[label_y],
                    mode="text",
                    text=[zone],
                    textposition="middle center",
                    showlegend=False,
                    textfont=dict(size=12, color="black")
                ))


            
            def line_to_boundary(x0, y0, dx, dy, R):
                """
                Extend a line from (x0, y0) in direction (dx, dy) until it hits circle radius R.
                Returns (x1, y1).
                """
                # Solve quadratic for t where (x0 + t*dx)^2 + (y0 + t*dy)^2 = R^2
                a = dx**2 + dy**2
                b = 2 * (x0*dx + y0*dy)
                c = x0**2 + y0**2 - R**2

                disc = b**2 - 4*a*c
                if disc < 0:
                    return None  # no intersection

                t1 = (-b + np.sqrt(disc)) / (2*a)
                t2 = (-b - np.sqrt(disc)) / (2*a)

                # Pick the farthest forward intersection
                t = max(t1, t2)
                return x0 + t*dx, y0 + t*dy


            # Straight ahead (Keeper)
            x1, y1 = line_to_boundary(batsman_pos[0], batsman_pos[1], 0, 1, boundary_radius)
            fig.add_trace(go.Scatter(
                x=[batsman_pos[0], 0],
                y=[batsman_pos[1], y1],
                mode="lines",
                line=dict(color="Grey", dash="dot", width=2),
                showlegend=False
            ))

            # Straight back (Bowler)
            x2, y2 = line_to_boundary(batsman_pos[0], batsman_pos[1], 0, -1, boundary_radius)
            fig.add_trace(go.Scatter(x=[batsman_pos[0], x2], y=[-batsman_pos[1], y2],
                                    mode="lines", line=dict(color="Grey", dash="dot", width=2), showlegend=False))

            # Cover (top left diagonal)
            x3, y3 = line_to_boundary(batsman_pos[0], batsman_pos[1], -1, -1, boundary_radius)
            fig.add_trace(go.Scatter(x=[batsman_pos[0], x3], y=[batsman_pos[1], y3],
                                    mode="lines", line=dict(color="Grey", dash="dot", width=2), showlegend=False))

            # Cow corner (top right diagonal)
            x4, y4 = line_to_boundary(batsman_pos[0], batsman_pos[1], 1, -1, boundary_radius)
            fig.add_trace(go.Scatter(x=[batsman_pos[0], x4], y=[batsman_pos[1], y4],
                                    mode="lines", line=dict(color="Grey", dash="dot", width=2), showlegend=False))

            # Horizontal left/right
            x5, y5 = line_to_boundary(batsman_pos[0], batsman_pos[1], 1, 0, boundary_radius)
            x6, y6 = line_to_boundary(batsman_pos[0], batsman_pos[1], -1, 0, boundary_radius)
            fig.add_trace(go.Scatter(x=[batsman_pos[0], x5], y=[batsman_pos[1], y5],
                                    mode="lines", line=dict(color="Grey", dash="dot", width=2), showlegend=False))
            fig.add_trace(go.Scatter(x=[batsman_pos[0], x6], y=[batsman_pos[1], y6],
                                    mode="lines", line=dict(color="Grey", dash="dot", width=2), showlegend=False))

            # Third-man (top left diagonal)
            x7, y7 = line_to_boundary(batsman_pos[0], batsman_pos[1], -1, 1, boundary_radius)
            fig.add_trace(go.Scatter(x=[batsman_pos[0], x7], y=[batsman_pos[1], y7],
                                    mode="lines", line=dict(color="Grey", dash="dot", width=2), showlegend=False))

            # Fine Leg (top right diagonal)
            x8, y8 = line_to_boundary(batsman_pos[0], batsman_pos[1], 1, 1, boundary_radius)
            fig.add_trace(go.Scatter(x=[batsman_pos[0], x8], y=[batsman_pos[1], y8],
                                    mode="lines", line=dict(color="Grey", dash="dot", width=2), showlegend=False))

            # Layout
            fig.update_layout(width=650, height=650,
                              clickmode="event+select",
                            xaxis=dict(range=[-55,55], fixedrange=True, visible=False),
                            yaxis=dict(range=[-55,55], fixedrange=True, visible=False, scaleanchor="x"),
                            plot_bgcolor="White", dragmode=False)
            return fig
        
        run_labels = {
                0: "0 runs",
                1: "1 run",
                2: "2 runs",
                3: "3 runs",
                4: "4 runs",
                6: "6 runs"
            }

        run_colors = {0: "grey", 1: "lightblue", 2: "yellow", 3: "orange", 4: "green", 6: "red"}
        # Plot previous shots
        fig = build_base_figure()
        for _, row in st.session_state.shots.iterrows():
            # color = "blue" if row["runs"]<4 else "orange" if row["runs"]<6 else "red"
            fig.add_trace(go.Scatter(
                x=[row["batsman_pos_x"], row["shot_x"]],
                y=[row["batsman_pos_y"], row["shot_y"]],
                mode="lines+markers",
                line=dict(color=run_colors.get(row["runs_off_bat"],"black"), width=2),
                marker=dict(size=8, color=run_colors.get(row["runs_off_bat"],"black")),
                showlegend=True
            ))



        def get_wagon_angles(batsman_pos, click_x, click_y):
            dx = click_x - batsman_pos[0]
            dy = batsman_pos[1]- click_y  # note: y reversed to make straight down = 0°
            angle_rad = math.atan2(dx, dy)  # swapped dx, dy
            angle_deg = (math.degrees(angle_rad)+180)%360
            # Mirror for left-handers
            if batsman_type == "R":
                angle_deg = (360 - angle_deg) % 360
            else:
                angle_deg=(360-angle_deg)%360
            return angle_deg

        

        def find_zone(angle, zones_dict):
            # Convert to sorted list of angles
            sorted_zones = sorted(zones_dict.items(), key=lambda x: x[1])
            for i, (zone, start_angle) in enumerate(sorted_zones):
                next_angle = sorted_zones[(i + 1) % len(sorted_zones)][1]
                if start_angle < next_angle:
                    if start_angle <= angle < next_angle:
                        return zone
                else:  # wrap-around 360°
                    if angle >= start_angle or angle < next_angle:
                        return zone
            return "Unknown"



        # Click Event
        click_data = plotly_events(fig, click_event=True, select_event=True,
                                   override_height=700, override_width=700)

        if click_data:
            shot_x, shot_y = click_data[0]["x"], click_data[0]["y"]
            
            shot_angle = get_wagon_angles(batsman_pos, shot_x, shot_y)
            # choose ranges according to batsman handedness
            active_zones = zones_range
            shot_zone = get_zone_from_ranges(shot_angle, active_zones)

            st.write(f"Clicked Zone: {shot_zone}, Angle: {shot_angle:.2f}")
            
            # --- Runs Selection ---
            st.markdown("### Runs Selection")

            # Run buttons 0-6
            cols = st.columns(7)
            runs_off_bat = None
            for i, col in enumerate(cols):
                if col.button(str(i)):
                    runs_off_bat = i
                    st.session_state.runs_off_bat = i

            # Extras selection
            extras = st.number_input("Extras", min_value=0, max_value=6, value=0, step=1)

            # Calculate team runs
            if "runs_off_bat" in st.session_state:
                runs_off_bat = st.session_state.runs_off_bat
            team_runs = (runs_off_bat or 0) + extras

            st.write(f"✅ Runs off bat: {runs_off_bat}, Extras: {extras}, Team Runs: {team_runs}")
                        
            ball_type = st.selectbox("Ball Type", ["Legal","No Ball","Wide","Bye","Leg Bye"])
            dismissal = st.selectbox("Dismissal Type", ["None","LBW","Bowled","Caught","Run Out","Stumped","C&B"])
            
            bowling_from=st.selectbox("Bowling from", ["Over the Wicket", "Round the Wicket"])
            bowling_end=st.selectbox("Bowling end", ["Pavilion End", "Opposite End"])
            if st.button("Add Ball"):
                # Base runs from user
                total_runs = (runs_off_bat or 0)  

                # ✅ Handle extras
                if ball_type == "No Ball":
                    total_runs += 1   # add 1 run for no-ball
                elif ball_type == "Wide":
                    total_runs += 1   # add 1 run for wide
                else:
                    total_runs+=extras
                # Update score
                st.session_state.runs += total_runs

                if dismissal!="None":
                    st.session_state.wickets +=1

                match_info = st.session_state.match_info  
                over=st.session_state.current_over +1 
                over_display = f"{st.session_state.current_over}.{st.session_state.current_ball}"
                # Store shot
                st.session_state.shots = pd.concat([
                    st.session_state.shots,
                    pd.DataFrame([{
                        "batsman": batsman, "batsman_type": batsman_type,
                        "bowler": bowler, "bowler_type": bowler_type,
                        "bowler_style": bowler_style, "pace_spin": bowler_pace_spin,
                        "bowling_end": bowling_end,"bowling_from": bowling_from,
                        "batsman_pos_x": batsman_pos[0], "batsman_pos_y": batsman_pos[1],
                        "shot_x": shot_x, "shot_y": shot_y, 
                        "runs_off_bat": runs_off_bat,"extras":extras,
                        "team_runs":total_runs, "ball_type": ball_type,
                        "over": over_display,
                        "Over No.": over,
                        "ball": st.session_state.current_ball,
                        "score": st.session_state.runs,
                        "wickets": st.session_state.wickets,
                        "dismissal": dismissal,
                        "Non-Striker":Non_Striker,
                        "Toss": match_info.get("Toss"),
                        "Toss won by": match_info.get("Toss_won_by"),
                        "Toss Decision": match_info.get("Toss_decision"),
                        "On-Field Umpire": match_info.get("umpire"),
                        "Leg-Umpire": match_info.get("leg_umpire"),
                        "3rd Umpire": match_info.get("third_umpire"),
                        "Match Referee": match_info.get("match_referee"),
                        "Match-No.": match_info.get("match_number"),
                        "Match Date": match_info.get("match_date"),
                        "Location": match_info.get("location"),
                        "Series": match_info.get("series_name"),
                        "Innings": innings,
                        "Batting Team":match_info.get("batting_team"),
                        "Bowling Team":match_info.get("bowling_team"),
                        "Format":match_info.get("Format"),
                        "Wagon-Wheel ": shot_zone
                    }])
                ], ignore_index=True)
                if ball_type=="Legal":

                    st.session_state.current_ball +=1
                    
                    if st.session_state.current_ball>6:
                        st.session_state.current_over +=1
                        st.session_state.current_ball=1
                fig.add_trace(go.Scatter(
                x=[batsman_pos[0], shot_x],
                y=[batsman_pos[1], shot_y],
                mode="lines+markers",
                line=dict(color="red", width=2),
                marker=dict(size=8, color="blue"),
                name="Shot"
                ))
                # Undo / Redo stack clear
                # st.session_state.redo_stack = []    
                st.rerun()

        # st.plotly_chart(fig, use_container_width=False,key="wagon_chart")



        # Display live score & table
        st.subheader(f"Live Score: {st.session_state.runs} / {st.session_state.wickets}")
        st.dataframe(st.session_state.shots)


        # --- Download Section ---
        st.subheader("📥 Download Data")

        # CSV
        csv = st.session_state.shots.to_csv(index=False).encode("utf-8")
        st.download_button(
            label="⬇️ Download CSV",
            data=csv,
            file_name="wagon_wheel_data.csv",
            mime="text/csv",
            key="download_csv"
        )

        # Excel
        output = io.BytesIO()
        with pd.ExcelWriter(output, engine="xlsxwriter") as writer:
            st.session_state.shots.to_excel(writer, index=False, sheet_name="WagonWheelData")
        excel_data = output.getvalue()

        st.download_button(
            label="⬇️ Download Excel",
            data=excel_data,
            file_name="wagon_wheel_data.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            key="download_excel"
        )

# # ------------------------------
# Page 3: Analysis
# ------------------------------
# fig = go.Figure()  
# if page == "Analysis":
#     st.title("Analysis Report")

#     df = st.session_state.shots.copy()
#     df["TeamInnings"] = df["Batting Team"] + " - Innings " + df["Innings"].astype(str)

#     runs_by_over = (
#         df.groupby(["TeamInnings","Over No."])["team_runs"]
#         .sum()
#         .reset_index()
#     )

#     # ✅ Manhattan Chart (grouped by innings if 2 innings)
#     fig = px.bar(
#         runs_by_over,
#         x="Over No.", 
#         y="team_runs",
#         color="TeamInnings",
#         barmode="group", orientation="v", 
#         title="Manhattan Chart (Runs per Over)"
#     )

#     # Add wicket markers
#     wickets = df[df["dismissal"] != "None"]   # rows where wicket fell
#     for _, row in wickets.iterrows():
#         over_no = row["Over No."]
#         team_innings = f"{row['Batting Team']} - Innings {row['Innings']}"

#         # Find height of that bar
#         bar_height_series = runs_by_over[
#             (runs_by_over["Over No."] == over_no) & 
#             (runs_by_over["TeamInnings"] == team_innings)
#         ]["team_runs"]

#         if not bar_height_series.empty:
#             bar_height = bar_height_series.values[0] + 1

       

#         # Add annotation "W" just above the bar
#         fig.add_annotation(
#             x=over_no,
#             y=bar_height + 1,     # place a little above bar
#             text="W",
#             showarrow=False,
#             font=dict(color="White", size=14, family="Arial Black"),
#             xanchor="center",yanchor="middle",
#             bgcolor="red",          # 🔴 background for annotation
#             borderpad=4,            # padding inside box
#             bordercolor="red",
#             borderwidth=1
#         )

    
#     fig.update_xaxes(
#     dtick=1,                  # step of 1
#     tickmode="linear",        # linear ticks
#     title="Overs"
# )
#     fig.update_yaxes(range=[0, runs_by_over["team_runs"].max() + 5])  # little padding
#     fig.update_layout(
#     dragmode=False  # disables drag/zoom but keeps hover
# )

#     st.plotly_chart(
#     fig,
#     config={
#         "displayModeBar": False,  # hides top toolbar
#         "scrollZoom": False,      # disables zoom with scroll
#         "displaylogo": False      # hides Plotly logo
#     }
# )

if page=="Pitch-Map":
    # st.set_page_config(layout="wide")


    if "ballmarks" not in st.session_state:
        st.session_state.ballmarks = []
        # st.title("🏏 Pitch Map with Length Zones")

    # Control buttons
    col1, col2, col3 = st.columns(3)
    with col1:
        if st.button("Clear Balls"):
            st.session_state.ballmarks = []
    with col2:
        if st.button("Undo Last"):
            if st.session_state.ballmarks:
                st.session_state.ballmarks.pop()
    with col3:
        if st.button("Next Ball"):
            st.session_state.next_ball_ready = True  # flag for capturing next ball



    # @st.cache_resource
    def create_base_pitch():
        
        fig = go.Figure()

    # ---------------- Pitch outline (slanted trapezoid) ----------------
    # Convert width: center = 0, left negative, right positive
        pitch_bottom_width = 3.66 / 2   # half-width from center
        pitch_top_width = 2.64 / 2      # half-width for batting crease
        bottom_y = 0                     # bowling end
        top_y = 22.56 - 1.22             # end of stumps (subtract stump extension)
        
        # Trapezoid points (clockwise)
        pitch_path = (
            f"M {-pitch_bottom_width},{bottom_y} "   # bottom-left
            f"L {pitch_bottom_width},{bottom_y} "    # bottom-right
            f"L {pitch_top_width},{top_y} "         # top-right (batting end narrow)
            f"L {-pitch_top_width},{top_y} Z"       # top-left
        )
        fig.add_shape(type="path", path=pitch_path,
                    fillcolor="#deb887", line=dict(color="white", width=2))

        

        

        # ---------------- Stumps ----------------
        stump_y = top_y-1.22
        stump_x_center = 0
        stump_width = 0.04
        stump_height = 3
        stump_x = [stump_x_center - 0.15, stump_x_center, stump_x_center + 0.15]
        for x in stump_x:
            fig.add_shape(type="rect",
                        x0=x-stump_width/2, x1=x+stump_width/2,
                        y0=stump_y, y1=stump_y+stump_height,
                        fillcolor="blue", line=dict(color="black"))
        
        # Bails
        fig.add_shape(type="line",
                    x0=stump_x[0]-stump_width/2, x1=stump_x[-1]+stump_width/2,
                    y0=stump_y+stump_height+0.02,
                    y1=stump_y+stump_height+0.02,
                    line=dict(color="brown", width=3))

        # ---------------- Batting crease ----------------
        crease_extension = 0.2
        crease_y = stump_y - 1.22
        # Batting crease (top)
        fig.add_shape(type="line",
                    x0=-pitch_top_width - crease_extension,
                    x1=pitch_top_width + crease_extension,
                    y0=crease_y,
                    y1=crease_y,
                    line=dict(color="white", width=3))
        fig.add_shape(type="line",
                    x0=-pitch_top_width - crease_extension,
                    x1=pitch_top_width + crease_extension,
                    y0=crease_y+1.22,
                    y1=crease_y+1.22,
                    line=dict(color="white", width=3))

        # ---------------- Bowling crease ----------------
        bowling_crease_y = bottom_y + 1.22  # mirrored
        fig.add_shape(type="line",
              x0=-pitch_bottom_width - crease_extension,
              x1=pitch_bottom_width + crease_extension,
              y0=bowling_crease_y,
              y1=bowling_crease_y,
              line=dict(color="white", width=3))
        # ---------------- Wide Guidelines ----------------
        # Real wide distance = 1.32 m from middle stump each side (total 2.64 m)
        wide_half = 1.32  

        # Scale proportionally with pitch width
        scale_factor = pitch_top_width / pitch_bottom_width

        # Top offset (narrowed because of trapezoid)
        wide_offset_top = wide_half * scale_factor
        wide_offset_bottom = wide_half

        # Left wide line (parallels left edge of pitch)
        fig.add_shape(
            type="line",
            x0=-wide_offset_bottom, y0=bowling_crease_y,
            x1=-wide_offset_top, y1=crease_y+1.22,
            line=dict(color="white", width=2)
        )

        # Right wide line (parallels right edge of pitch)
        fig.add_shape(
            type="line",
            x0=wide_offset_bottom, y0=bowling_crease_y,
            x1=wide_offset_top, y1=crease_y+1.22,
            line=dict(color="white", width=2)
        )


        stump_width = 0.08
        lbw_half_width_bottom = (3 * stump_width)   # 0.09 m at bowler's end
        scale_factor = pitch_top_width / pitch_bottom_width
        lbw_half_width_top = lbw_half_width_bottom * scale_factor  # scaled for trapezoid

        lbw_path = (
            f"M {-lbw_half_width_bottom},{bottom_y} "
            f"L {lbw_half_width_bottom},{bottom_y} "
            f"L {lbw_half_width_top},{stump_y } "
            f"L {-lbw_half_width_top},{stump_y } Z"
        )

        fig.add_shape(
            type="path",
            path=lbw_path,
            fillcolor="red",
            opacity=0.2,
            line=dict(color="red", width=1)
        )
        
        # ---------------- Distance markers from batsman's stumps ----------------
        distance_markers = [2, 4, 6, 8, 10, 12]  # in meters from batsman's stumps

        # Top of pitch = batsman's stumps
        y_stumps = stump_y   # top of stumps

        for d in distance_markers:
            # y position measured back from batsman's stumps
            y_pos = y_stumps - d
            
            # Interpolate trapezoid width at this y
            y_ratio = (y_pos - bottom_y) / (top_y - bottom_y)  # 0 at bottom, 1 at top
            left_x = -pitch_bottom_width * (1 - y_ratio) - pitch_top_width * y_ratio
            right_x = pitch_bottom_width * (1 - y_ratio) + pitch_top_width * y_ratio
            label_x = left_x + 0.05  # small offset inside line
        
            fig.add_annotation(
                x=label_x,
                y=y_pos+0.3,
                text=f"{d} m",
                showarrow=False,
                font=dict(color="white", size=15),
                xanchor="left",
                yanchor="middle"
            )
            fig.add_shape(
                type="line",
                x0=left_x, x1=right_x,
                y0=y_pos, y1=y_pos,
                line=dict(color="white", width=1, dash="dot")
            )
        # --- Invisible grid trace to capture clicks ---
        grid_x, grid_y = np.meshgrid(
            np.linspace(-pitch_bottom_width, pitch_bottom_width, 100),
            np.linspace(bottom_y, top_y, 100)
        )
        fig.add_trace(go.Scatter(
            x=grid_x.flatten(), y=grid_y.flatten(),
            mode="markers",
            marker=dict(size=1, opacity=0),
            name="ClickCapture",

            showlegend=False
        ))

        # # --- Real ball markers ---
        # if st.session_state.ballmarks:
        #     fig.add_trace(go.Scatter(
        #     x=[p["x"] for p in st.session_state.ballmarks],
        #     y=[p["y"] for p in st.session_state.ballmarks],
        #     mode="markers",
        #     marker=dict(size=18, color="red", line=dict(color="black", width=2), symbol="circle"),
        #     name="Balls",
        # ))

        fig.update_layout(
            width=700, height=800,
            plot_bgcolor="black",paper_bgcolor="black",
            clickmode="event+select",
            xaxis=dict(range=[-2, 2], visible=False,zeroline=False,fixedrange=True),
            yaxis=dict(range=[-2, 24], visible=False,zeroline=False,fixedrange=True),
            showlegend=False,
            dragmode=False
        )
        return fig

    # # ---------------- Initialize Base Pitch ----------------
    # if "base_fig" not in st.session_state:
    #     st.session_state.base_fig = create_base_pitch()

    # ---------------- Plot & Capture Clicks ----------------
    fig = create_base_pitch()

    for p in st.session_state.ballmarks:
        fig.add_trace(go.Scatter(
            x=[p["x"]],
            y=[p["y"]],
            mode="markers",
            marker=dict(size=16, color="red", line=dict(color="black", width=2), symbol="circle"),
            name="Ball"
        ))
    
    # ---------------- Main Interaction ----------------
    clicked = plotly_events(fig,
                            click_event=True, select_event=True,
                            override_height=700, override_width=700)

    if clicked and len(clicked) > 0:
        if st.session_state.get("next_ball_ready", True):  # default True so first ball works
            point_x, point_y = clicked[0]["x"], clicked[0]["y"]
            st.session_state.ballmarks.append({"x": point_x, "y": point_y})
            st.session_state.next_ball_ready = False
            fig.add_trace(go.Scatter(
            x=[point_x],
            y=[point_y],
            mode="markers",
            marker=dict(size=18, color="red"),
            # , line=dict(color="black", width=2),
            
            name="Balls"
        ))
            st.rerun()
    # st.write("Clicked output:", clicked)

    
    # Always rebuild with marks
    # fig = st.session_state.base_fig
    # st.plotly_chart(fig, use_container_width=True, key="updated_plot")
        # --- Table ---
    if st.session_state.ballmarks:
        st.subheader("⚡ Ball Points")
        df = pd.DataFrame(st.session_state.ballmarks)
        df.index = df.index + 1
        df.index.name = "Ball #"
        st.dataframe(df.style.format({"x": "{:.2f}", "y": "{:.2f}"}))
    
# if page=="Wagon+Pitch":
#     st.title("🏏 Wagon Wheel + Pitch")

#     # ---------------- Session State ----------------
#     if "shots" not in st.session_state:
#         st.session_state.shots = pd.DataFrame(columns=["shot_x", "shot_y", "runs_off_bat"])

#     # ---------------- Base Figure Builder ----------------
#     def build_base_figure():
#         fig = go.Figure()

#         # ---------------- Field Outline ----------------
#         boundary_radius = 80  # adjust radius
#         theta = np.linspace(0, 2*np.pi, 360)
#         boundary_x = boundary_radius * np.cos(theta)
#         boundary_y = boundary_radius * np.sin(theta)

#         fig.add_trace(go.Scatter(
#             x=boundary_x,
#             y=boundary_y,
#             mode="lines",
#             line=dict(color="black", width=2),
#             showlegend=False
#         ))
#         # # 30-yard circle (27.4m)
#         # inner_radius = 27.4
#         # inner_x = [inner_radius * go.layout.polar.RadialAxis()._trig.cos(t*3.14/180) for t in theta]
#         # inner_y = [inner_radius * go.layout.polar.RadialAxis()._trig.sin(t*3.14/180) for t in theta]
#         # fig.add_trace(go.Scatter(x=inner_x, y=inner_y, mode="lines", line=dict(color="gray", dash="dot"), name="30-yard"))

#         # ---------------- Pitch (Trapezoid) ----------------
#         pitch_bottom_width = 1.83  # half width bottom
#         pitch_top_width = 1.32     # half width top
#         bottom_y = -9.14           # bowler end
#         top_y = 9.14               # batsman end

#         pitch_path = (
#             f"M {-pitch_bottom_width},{bottom_y} "
#             f"L {pitch_bottom_width},{bottom_y} "
#             f"L {pitch_top_width},{top_y} "
#             f"L {-pitch_top_width},{top_y} Z"
#         )
#         fig.add_shape(type="path", path=pitch_path,
#                     fillcolor="#deb887", line=dict(color="white", width=2))

#         # ---------------- Stumps ----------------
#         stump_y = top_y - 0.5
#         stump_width = 0.04
#         stump_height = 0.5
#         stump_x_positions = [-0.15, 0, 0.15]
#         for x in stump_x_positions:
#             fig.add_shape(type="rect",
#                         x0=x-stump_width/2, x1=x+stump_width/2,
#                         y0=stump_y, y1=stump_y+stump_height,
#                         fillcolor="blue", line=dict(color="black"))

#         # ---------------- Crease ----------------
#         crease_y = top_y - 0.8
#         crease_extension = 0.3
#         fig.add_shape(type="line",
#                     x0=-pitch_top_width-crease_extension, x1=pitch_top_width+crease_extension,
#                     y0=crease_y, y1=crease_y,
#                     line=dict(color="white", width=2))

#         # ---------------- Layout ----------------
#         fig.update_layout(
#             width=700, height=700,
#             xaxis=dict(scaleanchor="y", showgrid=False, zeroline=False, visible=False),
#             yaxis=dict(showgrid=False, zeroline=False, visible=False),
#             plot_bgcolor="white",
#             margin=dict(l=10, r=10, t=10, b=10)
#         )
#         return fig

#     # ---------------- Main ----------------
#     st.title("🏏 Wagon Wheel with Central Pitch")

#     # Build figure
#     fig = build_base_figure()

#     # Add saved shots
#     run_colors = {0: "gray", 1: "blue", 2: "blue", 3: "orange", 4: "red", 6: "purple"}
#     for _, row in st.session_state.shots.iterrows():
#         fig.add_trace(go.Scatter(
#             x=[0, row["shot_x"]],
#             y=[0, row["shot_y"]],
#             mode="lines+markers",
#             line=dict(color=run_colors.get(row["runs_off_bat"], "black"), width=2),
#             marker=dict(size=8, color=run_colors.get(row["runs_off_bat"], "black")),
#             name=f"Runs {row['runs_off_bat']}"
#         ))

#     st.plotly_chart(fig, use_container_width=True)

#     # ---------------- Table ----------------
#     st.subheader("Saved Shots Data")
#     st.dataframe(st.session_state.shots)

