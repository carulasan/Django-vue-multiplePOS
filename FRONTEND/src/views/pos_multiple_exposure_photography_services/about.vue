<template>
     <div>
         <div class="row">
             <div class="col-xs-12 col-sm-12 col-md-12 col-lg-12">
                <aboutComponent />
             </div>
             
                <div class="col-xs-12 col-sm-12 col-md-12 col-lg-12" style="text-align:center;padding:10px; font-size : 20px">
                    Printer Configuration
                    <div><small> <a href="https://drive.google.com/file/d/16-J3hmiHDMZl4_TD10qGyxeL3MX1JVeo/view?usp=sharing">Printer Driver</a></small></div>
                </div>
          

             <div class="col-xs-12 col-sm-12 col-md-12 col-lg-12">
                  <div class="row">
                     <div class="col-xs-12 col-sm-12 col-md-12 col-lg-12 center" style="text-align:center;padding:10px; font-size : 15px; margin:auto">
                         <div> Please login google account to configure google cloud print.</div>
                         <div><small>In this method Smart Phone devices will allow to print reciepts from POS running on browser to the thermal printer installed in a computer.</small></div>
                       <div style="text-align:center; margin:auto; width:100% ; padding:5px">
                       <q-btn color="primary" flat  @click="onSignIn"  >
                          <img src="https://img.icons8.com/color/48/000000/google-cloud-print--v1.png"/>
                       </q-btn>

                       </div>
                    </div>
                </div>
                    <div class="row">
                        <div class="col-xs-12 col-sm-12 col-md-12 col-lg-12 center" style="text-align:center;padding:10px; font-size : 15px; margin:auto">
                            Test Print Here!
                        <div style="text-align:center;">
                                <q-btn color="secondary" icon="print"  flat @click="print_test" />
                        </div>
                        </div>
                    </div>

             
             </div>
             <div class="col-xs-12 col-sm-8 col-md-12 col-lg-12">
                    <div><strong>Icons Use</strong></div>
                   <div> <a href="https://icons8.com/">Icons8</a></div>
                    <div><a href="https://material.io/resources/icons/">Material Icon</a></div>
             </div>
              <div class="col-xs-12 col-sm-8 col-md-12 col-lg-12" style="margin-top:20px">
                    <div><strong>About Developer</strong></div>
                   <div><small>Cyrene Brylle Carulasan</small></div>
                   
                    <div><a href="http://carulasanportfolio.herokuapp.com">Portfolio</a></div>
             </div>
         </div>
          <testPrint id="print" />
     </div>
</template>
<script>
import aboutComponent from '../../components/pos_mutlple_exposure_photgraphy_services/about_component/aboutComponent.vue'
import testPrint from '../../components/pos_mutlple_exposure_photgraphy_services/printable_design/testPrint.vue'

import { mapState } from 'vuex';
export default {
    name: "Home",
     computed : {
        ...mapState([
            'global_hostname',
        ])
    },
    components:{
    aboutComponent,
        
        testPrint,

    },
    methods : {
         print_test(){
            popup()
                function popup() {
                        var divToPrint = document.getElementById('print');
                        var popupWin = window.open('', '_blank', 'width=300,height=300');
                        popupWin.document.open();
                        popupWin.document.write("<html><head><link rel='stylesheet'  href='https://cdnjs.cloudflare.com/ajax/libs/animate.css/4.0.0/animate.min.css' /> <style> @page{margin:0;} table{  font-family: 'Montserrat', sans-serif; }</style> </head><body onload='window.print()'>" + divToPrint.innerHTML + '</html>');
                        popupWin.document.close();
                }
        },
  
          onSignIn() {
       
                window.open('https://www.google.com/cloudprint#jobs',)
   
      },
    }
}
</script>
<style lang="scss" >
</style>