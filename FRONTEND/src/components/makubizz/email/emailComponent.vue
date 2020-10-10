<template>
     <div class="row">
         <div class="col-xs-12 col-sm-12 col-md-12 col-lg-12" style="text-align:center;padding:10px; font-size : 20px">
            Mail
         </div>
         
         <div class="col-xs-12 col-sm-12 col-md-12 col-lg-12" style="text-align:left;">

                <q-input v-model="model_from" type="text" dense label="From" />
                <q-input v-model="model_to" type="text" dense label="to" />
                 <q-input v-model="model_subject" type="text" dense label="Subject" />
                <div>Body</div>
                       <q-editor v-model="model_message" min-height="5rem" />

                 <q-btn color="primary" icon="send" label="Send" @click="send_mail" />

              
                
         </div>
     </div>
</template>
<script>
import { mapState } from 'vuex';
import axios from 'axios'

export default {
    name: "Home",
    computed: {
        ...mapState([
            'global_hostname',
        ])
    },
    data() {
        return {
            model_from: 'wilmarstudio1950@gmail.com',
            model_to : '',
            model_message : '',
            model_subject : '',
        }
    },
    methods : {
            send_mail(){
                    
                    
                    let data = new FormData();
                    data.append('email_from' , this.model_from);
                    data.append('email_to' , this.model_to );
                    data.append('subject',this.model_subject);
                    data.append('content',this.model_message);

                    axios.post(`${this.global_hostname}/mail/`, data )
                        .then((response) => {
                                this.$q.notify({ //put dollor sign(q)
                                     message: `Successfully Sent!`,
                                     timeout: 3000, // in milliseconds; 0 means no timeout
                                    color: 'green',
                                    textColor: 'white', // if default 'white' doesn't fit
                                    icon: 'check', //or  avatar: 'statics/boy-avatar.png',
                                    position: 'top', // 'top', 'left', 'bottom-left' etc.
                                })
                                
                                console.log(response.data);
                                console.log(response.status);
                                console.log(response.statusText);
                                console.log(response.headers);
                                console.log(response.config);

                               
          
                            
                        })
                        .catch((error) => {
                                 this.$q.notify({ //put dollor sign(q)
                                     message: `Error!`,
                                     timeout: 3000, // in milliseconds; 0 means no timeout
                                    color: 'green',
                                    textColor: 'white', // if default 'white' doesn't fit
                                    icon: 'check', //or  avatar: 'statics/boy-avatar.png',
                                    position: 'top', // 'top', 'left', 'bottom-left' etc.
                                })
                                console.log(error)

                        });
                    
            }
    }

}
</script>
<style lang="scss" >
</style>