<template>
     <div style="padding-bottom : 100px">
         <div class="row">
             <div class="col-xs-12 col-sm-12 col-md-10 col-lg-8" style="text-align :left; margin:auto;">
                 <h4 style="padding : 0; margin : 0px ; ">Welcome Back!</h4>
                  <h6 style="padding : 0; margin : 0px ; font-size : 15px">Monitor your pending regularly</h6>
             </div>
         </div>
         <div class="row" style="margin-top : 20px">
             <div class="col-xs-12 col-sm-12 col-md-10 col-lg-8" style="margin:auto;">
                    <labelcomponent />
             </div>
         </div>
          <div class="row"  >
               <div class="col-xs-12 col-sm-12 col-md-10 col-lg-8" style="margin:auto; ">
                       
                        <div class="row">
                            <div class="col-xs-12 col-sm-12 col-md-12 col-lg-12">
                                 <pendingTable />
                            </div>
                            <div  class="col-xs-12 col-sm-12 col-md-8 col-lg-8" style="margin:auto;">
                                    <totalearnedChart />
                                    </div>
                                    <div  class="col-xs-12 col-sm-12 col-md-4 col-lg-4" style="margin:auto; ">
                                            <recent /> 
                                    </div>
                        </div>
                </div>
             
            
         </div>
           
     </div>
</template>
<script>
import labelcomponent from '../../components/pos_mutlple_exposure_photgraphy_services/dashboard_component/label_component.vue'
import totalearnedChart from '../../components/pos_mutlple_exposure_photgraphy_services/dashboard_component/totalearnedChart.vue'
import pendingTable from "../../components/pos_mutlple_exposure_photgraphy_services/pending/pendingTable.vue"
import recent from  "../../components/pos_mutlple_exposure_photgraphy_services/dashboard_component/recentActivities.vue"

import { Loading } from 'quasar' 


export default {
    name: "dashboard",
    components:{
    labelcomponent,
    totalearnedChart,
    pendingTable,
    recent,
    
},mounted () {
     Loading.hide();
},
}
</script>
<style lang="scss" >
</style>