import streamlit as st
import base64
import random
from modelClasses import emotionRecogniationSystem, musicRecommendationSystem
import time

st.markdown("## 🎵 MoodTune", text_alignment='center')
st.markdown("### Music that matches your mood", text_alignment='center')

if 'mainPageActive' not in st.session_state:
    st.session_state['mainPageActive'] = False

if 'sideBarActive' not in st.session_state:
    st.session_state['sideBarActive'] = True

if 'emotionDetectionSystem' not in st.session_state: 
    st.session_state['emotionDetectionSystem'] = emotionRecogniationSystem('facial_model_raf_best.keras')


emotion = {
    'Happy': '😊',
    'Neutral': '😐',
    'Surprise': '😲',
    'Angry': '😡',
    'Sad': '😢'
}







# function
def getBase64Image(image_path):
    with open(image_path, "rb") as img_file:
        return base64.b64encode(img_file.read()).decode()

# Callback Fucntion
def activebutton():
    st.session_state['btn'] = True

def reset():
    st.session_state['status'] = 0
    st.session_state.res_emotion = 'N/A'

    st.session_state.action_btn1 = False

    st.session_state.action_btn2 = False

    st.session_state.action_btn3 = False

    st.session_state.songs = None

def buttonClick(active: str):
    if active == 'action_btn1':
        st.session_state['emotionDetectionSystem'].run()

    st.session_state[active] = True
    if st.session_state['status'] >= 66:
        st.session_state['status'] = 100
        return

    st.session_state['status'] += 33

def analyzeEmotion():
    st.session_state['res_emotion'] = st.session_state['emotionDetectionSystem'].getEmotion()
    del st.session_state['emotionDetectionSystem']
    buttonClick(active = 'action_btn2')

def recommendeSong():
    buttonClick(active = 'action_btn3')
    emotion_queries = {
        "Happy": "cheerful upbeat feel good English songs",
        "Sad": "sad emotional heartbreak Hindi songs",
        "Angry": "aggressive intense rage rock Hindi or English songs",
        "Surprise": "surprising unexpected dramatic exciting energetic English songs",
        "Neutral": "calm mellow soft background easy listening English songs"
    }
    st.session_state['songs'] = st.session_state['musicSystem'].recommendeSong(emotion_queries[st.session_state['res_emotion']], n = 3)



# Sidebar
if st.session_state['sideBarActive']:
    with st.sidebar:
        st.markdown('# ENTER SPOITFY CRENDENTIAL', text_alignment = 'center')
        with st.form(key = 'user_crenditial_form', border = False):
            st.text_input(label = 'CLIENT ID', key = 'clientId')
            st.text_input(label = 'CLIENT SECRET', key = 'clientSecret')
            st.text_input(label = 'REDIRECT URL', key = 'redirectUrl')

            st.form_submit_button('Connect....', on_click  = activebutton)
        




# Main Page
try:
    
    if st.session_state['btn']:

        if 'musicSystem' not in st.session_state: st.session_state['musicSystem'] = musicRecommendationSystem(st.session_state['clientId'], st.session_state['clientSecret'], st.session_state['redirectUrl'])

        st.session_state['mainPageActive'] = True
        st.session_state['sideBarActive'] = False
        
        if 'res_emotion' not in st.session_state: st.session_state.res_emotion = 'N/A'

        if 'action_btn1' not in st.session_state: st.session_state.action_btn1 = False

        if 'action_btn2' not in st.session_state: st.session_state.action_btn2 = False

        if 'action_btn3' not in st.session_state: st.session_state.action_btn3 = False

        if 'songs' not in st.session_state: st.session_state.songs = None
        
        st.session_state['btn'] = False
        st.rerun()

    if st.session_state['mainPageActive']:
        if 'status' not in st.session_state: st.session_state.status = 0
        bar = st.progress(st.session_state['status'])

        with st.columns(1, border = True,)[0]:
            st.space(10)    
            st.html(
                f'''
                    <p style = "font-size: 12px; color: red; font-weight: bold">
                        Please use the application in well litted environment. Ensure the face is clearly visible to the camera, with sufficient  lighting. Avoid dark places, strong backlighting, and harsh shadows on your face for accurate facial emotion detection.'
                    </p>
                
                    <div style="display: flex; justify-content: center;">
                        <img style = "width: 50px" src="data:image/png;base64,{getBase64Image("camera.png")}">
                    </div>
                '''
            )
        
            st.space(5)
        
            if not st.session_state['action_btn1']:
                with st.container(horizontal = True, horizontal_alignment ='center'):
                    st.button(f'TURN ON', on_click = buttonClick, args = ('action_btn1',), icon = 'spinner')
            else: 
                st.markdown('#### EMOTION IS CAPTURED', text_alignment='center')
                with st.container(horizontal = True, horizontal_alignment ='center'):
                    st.button(f'RESET', on_click = reset, icon = 'spinner')
        
            st.space(10)



        with st.columns(1, border = True)[0]:

            st.space(5)

            # Activation of Emotion Captured ....
            if not st.session_state['action_btn1']: st.markdown(f"### N/A")
            else:
                with st.container(horizontal = 'True', horizontal_alignment = 'distribute', vertical_alignment = 'center', gap = 'xsmall'):

                    # Activation of Analayze Emotion button.....
                    if not(st.session_state['action_btn2']): 
                        st.markdown(f"### N/A")
                        st.button('ANALYZE EMOTION', on_click = analyzeEmotion, icon = 'spinner')   

                    else: 
                        st.markdown(f"### { emotion[st.session_state['res_emotion']] }")
                        with st.container(gap='xxsmall', vertical_alignment = 'center'):
                            st.html('<span style = "color: Cyan; font-weight: bold; font-size: 20px;">MOOD</span>')
                            st.markdown(f"##### { st.session_state['res_emotion'] }")
                        st.button('RECOMMENDE', icon = 'spinner', on_click = recommendeSong)
    
            st.space(5)
            
            if st.session_state['action_btn3']:
                st.markdown('#### RECOMMENDED SONGS')
    
                for i, song in enumerate(st.session_state['songs']):
                    with st.container(horizontal = True, border = True, horizontal_alignment = 'distribute', vertical_alignment = 'center'):
                        st.image(song['albumUrl'], width = 70)
    
                        with st.container(vertical_alignment = 'center', gap = 'xxsmall'):
                            st.markdown(f"{song['name']}")
                            st.markdown(f"{song['artistName']}")
    
                        st.button(
                            "PLAY",key = f"playBtn{i + 1}", icon = ":material/play_arrow:", on_click = st.session_state['musicSystem'].playSong,
                            args = (song["uri"],), width = 150
                        )
                    
                if st.session_state['playBtn1']: print(f"First Song Played")
    
                if st.session_state['playBtn2']: print(f"Secound Song Played")
    
                if st.session_state['playBtn3']: print(f"Third Song Played")

except Exception as e:
    print(e)
    

        

        













