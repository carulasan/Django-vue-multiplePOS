<template>
     <div class="row">
         <div class="col-xs-12 col-sm-8 col-md-8 col-lg-4" style="margin:auto;text-align:center;">
         <loginComponent />
         </div>
     </div>
</template>
<script>


import loginComponent from '../../components/pos_mutlple_exposure_photgraphy_services/loginComponent.vue'


import {mapMutations} from 'vuex'

export default {
    name: "login",
    components:{
    loginComponent,
},
    data() {
        return {
           
        }
    },
      methods: {
          ...mapMutations(['mutate_backend_hostname'])
        
    },
    mounted () {
      
        var hostname = ''

        if (process.env.NODE_ENV == 'development') {
          
            if (localStorage.getItem('backend_server') == null) {

                        var data = prompt('Please Enter Server Hostname with Port. Ex. http://192.168.100.107:4000')
                        if(data == null || data == ""){
                            alert('Please Contact a Software Engineer!')
                            window.location.reload()
                        }else{
                             localStorage.setItem('backend_server',data)
                        }
                    hostname = localStorage.getItem('backend_server')
            }else{
                hostname = localStorage.getItem('backend_server')
            }
           
        }else{  
            if (window.location.port == "") {
                    //set hostname server
                    localStorage.setItem('backend_server','http://'+window.location.hostname)
                    hostname = localStorage.getItem('backend_server')
            } else{

                localStorage.setItem('backend_server','http://'+window.location.hostname+':'+window.location.port)
                hostname = localStorage.getItem('backend_server')
            } 
            
        }

        this.mutate_backend_hostname(hostname)
    }
   
}
</script>
<style lang="scss" >
</style>