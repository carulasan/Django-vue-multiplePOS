<template>
     <div class="row" style="padding:20px">
      <div class="col-xs-12 col-sm-12 col-md-8 col-lg-8" style="margin:auto;text-align:center;">
             <div class="col-xs-12 col-sm-12 col-md-12 col-lg-12">
             
             <img style="max-height : 200px ;max-width : 200px ; margin: auto" alt="logo" :src="global_hostname+'/wilmarMediaFiles/MediaFiles/logo_vAhqTMK_ytMrfkE.JPG'">
         </div>
         
             
              <div class="col-xs-12 col-sm-12 col-md-12 col-lg-12" style="text-align:center;padding:10px; font-size : 20px ; font-weight : 800">
             Login
              </div>
           
        
         <div class="col-xs-12 col-sm-12 col-md-12 col-lg-12">
             <q-input v-model="model_username"  type="text" style="margin-bottom : 5px" label="Username" />
             
            <q-input v-model="model_password" @keyup.enter="event_login" style="margin-bottom : 10px" :type="isPwd ? 'password' : 'text'"  label="Password" >
                <template v-slot:append>
                    <q-icon
                        :name="isPwd ? 'visibility_off' : 'visibility'"
                        class="cursor-pointer"
                        @click="isPwd = !isPwd"
                    />
                </template>
            </q-input>

             <q-btn  style="width : 100%" color="secondary" outline  label="login" @click="event_login" />
         </div>
         
      
      </div>
      
         <q-dialog full-width full-height  v-model="dialog_deployment" persistent>
             <q-card>
                 <div class="row">
                     <div class="col-xs-12 col-sm-10 col-md-8 col-lg-6" style="margin:auto;">
                          <div class="col-xs-12 col-sm-12 col-md-12 col-lg-12">
                                <div class="col-xs-12 col-sm-12 col-md-12 col-lg-12" style="text-align:center;padding:10px; font-size : 20px">
                                        System Deployment
                                </div>
                                <div class="col-xs-12 col-sm-12 col-md-12 col-lg-12" style="text-align:center;padding:10px; font-size : 20px">
                                        <small>Create Administrator</small>
                                </div>
                                
                                <q-input v-model="model_firstname_create" type="text" style="margin-bottom : 5px" dense label="First Name" />
                                <q-input v-model="model_lastname_create" type="text" style="margin-bottom : 5px" dense label="Last Name" />
                                <q-input v-model="model_email_create" type="text" style="margin-bottom : 5px" dense label="Email" />
                                <q-input v-model="model_username_create" type="text" style="margin-bottom : 5px" dense label="Create Username" />
                                <q-input v-model="model_password_create" type="text" style="margin-bottom : 5px" hint="Please enter temporary password. You must change your password once you log in. " dense label="Create Password" />
                                <q-btn  color="secondary" outline  label="create" @click="create_superuser" />

                            </div>


                     
                     </div>
                 </div>
            </q-card>
         </q-dialog>

       
     </div>
</template>
<script>

import { mapActions } from 'vuex';
import { mapState } from 'vuex';

import axios from "axios";




export default {
    name: "loginComponent",
   
    data() {
        return {
            dialog_deployment : false,
            model_username: '',
            model_password : '',
            isPwd : true,
            model_firstname_create : '',
            model_lastname_create : '',
            model_email_create : '',
            model_username_create : '',
            model_password_create : '',
        }
    },
    
     computed : {
        ...mapState([
            'global_hostname',
            'modules_properties_deployments',
            'config'
        ])
    },
    methods : {
          ...mapActions([
            'actions_login', //also supports payload `this.nameOfAction(amount)` 
            'action_login_get_id',
            'get_companyInformation',
            'action_getImages'
        ]),
        
          

            event_login(){
                       
                      
                        
                       this.actions_login({username : this.model_username , password : this.model_password})
                       
                        
            },
        
        post_function(payload){
            axios.post(`${this.global_hostname}/api/AccessLevel/`,payload,this.config)
            .then(res => {
                console.log(res)
            })
            .catch(err => {
                console.log(err); 
            })
        },
            
        event_access_level_instance(id){
           
            for (let index = 0; index < this.modules_properties_deployments.length; index++) {
                const element = this.modules_properties_deployments[index];
                 var payload = 
                            {
                           
                            "users_instance": `${this.global_hostname}/api/user/${id}/`,
                            "moduleName": element.name,
                            "view": element.view,
                            "edit": element.edit,
                            "add": element.add,
                            "delete": element.delete,
                            "printInformation": element.print,
                           
                        }
                        console.log('access')
                        console.log(payload)
                         this.post_function(payload)
                        if (index == this.modules_properties_deployments.length - 1) {
                            
                                this.$q.notify({ //put dollor sign(q)
                                     message: `Employee Access Level Successfully Save!`,
                                     timeout: 3000, // in milliseconds; 0 means no timeout
                                    color: 'primary',
                                    textColor: 'white', // if default 'white' doesn't fit
                                    icon: 'check', //or  avatar: 'statics/boy-avatar.png',
                                    position: 'top-right', // 'top', 'left', 'bottom-left' etc.
                                })
                                   
                             this.$q.loading.show({ message : 'Please wait ...... 10 seconds',})
                                    
                                    
                                setTimeout(() => {
                                         this.$q.loading.hide()
                                         window.location.reload()
                                }, 10000);
                               
                                
                        }

                
            }
            
        },
            create_superuser(){
            let data = new FormData()
            data.append('firstname' , this.model_firstname_create)
            data.append('lastname',this.model_lastname_create)
            data.append('email',this.model_email_create)
            data.append('username',this.model_username_create)
            data.append('password',this.model_password_create)
            data.append('is_superuser',1)
            axios.post(`${this.global_hostname}/create_user_employee/`, data,this.config)
            .then(res => {
                
               console.log(res); 
                if (res.data.status == true) {
                    this.event_access_level_instance(res.data.id)
                          this.$q.notify({ //put dollor sign(q)
                     message: `New Employee Account Successfully Save!`,
                     timeout: 3000, // in milliseconds; 0 means no timeout
                    color: 'primary',
                    textColor: 'white', // if default 'white' doesn't fit
                    icon: 'check', //or  avatar: 'statics/boy-avatar.png',
                    position: 'top', // 'top', 'left', 'bottom-left' etc.
                })
               
                }else{
                      this.$q.notify({ //put dollor sign(q)
                     message: `Error Please Try Again!`,
                     timeout: 3000, // in milliseconds; 0 means no timeout
                    color: 'red',
                    textColor: 'white', // if default 'white' doesn't fit
                    icon: 'error', //or  avatar: 'statics/boy-avatar.png',
                    position: 'bottom', // 'top', 'left', 'bottom-left' etc.
                })
               
                }
              
                
            })
            .catch(err => {
                alert('error')
                console.log(err); 
            })

            },
            usersLength(){
                axios.get(`${this.global_hostname}/usersLength/`,)
                .then(function (response) {
                    
                    if (parseInt(response.data.usersLength) == 0) {
                                this.dialog_deployment = true
                    }
                    
                })
                .catch(function (error) {
                    console.log(error); 
                })
            },
    },
mounted()
    {
        
    


    },
    beforeMount(){
        
        this.action_getImages()
        this.usersLength()
       
    },
 

}
</script>
<style lang="scss" >
</style>