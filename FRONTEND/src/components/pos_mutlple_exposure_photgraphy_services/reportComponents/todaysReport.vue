<template>
  <div class="row" style="padding : 10px">
      <div class="col-xs-12 col-sm-12 col-md-12 col-lg-12 myitem shadow-1" style="border-radius:  10px;" >  
          <q-btn  @click="dialog_expense = true"  color="secondary shadow-0" size="md"  flat  icon="science" label="Earned Report"  />
          <q-item  @click="dialog_expense = true" clickable dense class="employees_account_item" style="margin:10px">
             
             <div class="row" style="margin:auto;">
                  <div class="col-xs-12 col-sm-12 col-md-12 col-lg-12" >
                         <img src="https://img.icons8.com/clouds/100/000000/peso-symbol.png" width="30"/>
                  </div>
                    <div class="col-xs-12 col-sm-12 col-md-12 col-lg-12">
                         <q-item-label class="employeename" style="text-align :center">&#8369;{{ compute_earnedToday }}</q-item-label>
                        <q-item-label caption style="text-align :center"><small>Totay's Earned</small> </q-item-label>
                  </div>
              </div>
             
             
             
          
          </q-item>
          

      </div>
      <q-dialog full-width full-height v-model="dialog_expense" persistent>
          <q-card>
              <q-bar style="position : sticky" dark class="bg-secondary text-white">
                  <q-btn dense flat round icon="close"   v-close-popup color="white" />
                  <div class="col text-center text-weight-bold">
                         Today's Earned Report
                  </div>
              </q-bar>
              <div class="row">
                       <div class="col-xs-12 col-sm-12 col-md-12 col-lg-12" style="text-align:center;padding:10px; font-size : 20px ; margin:auto;">
                            <q-item    dense class="employees_account_item" style="margin:10px">
              <q-item-section top avatar>
                      <img src="https://img.icons8.com/clouds/100/000000/peso-symbol.png" width="30"/>
              </q-item-section>
              <q-item-section>
                       <q-item-label class="employeename">&#8369;{{ compute_earnedToday }}</q-item-label>
                        <q-item-label caption style="text-align :left"><small>Totay's Earned</small> </q-item-label>
               </q-item-section>
          
          </q-item>
          
                            </div>

              </div>

   
              <q-card-section>
                
                  <todaysReportComponents />
               
              </q-card-section>
              
          </q-card>
      </q-dialog>
      
  </div>
</template>
<script>

import todaysReportComponents from './todaysReportComponents.vue'

import { mapGetters } from 'vuex'




export default {
    name: "todaysReport",
    components: {
        todaysReportComponents ,
        }
        ,
    computed : {
      
        ...mapGetters([
            'getters_today_sales'
        ]),
        compute_earnedToday(){
            var total = 0
            this.getters_today_sales.forEach(
                (el)=>{
                    total  = total + parseFloat(el.totalAmmount)
                }
            )
            return total
        }
      
    },

    data () {
        return {
            dialog_expense : false
        }
    },
    methods : {
       
    },
    mounted (){
       
    }
    
}
</script>
<style lang="scss" >
.myitem{
    padding : 10px;
    // text-align: center;
    // margin:auto; 
    
}
.employeename{
    text-align: left;
}
.printSummary{
    display: none;
}
</style>