<template>
  <div class="row">
     <div class="col-xs-12 col-sm-12 col-md-12 col-lg-12" style="margin:auto; ">
                <q-breadcrumbs>
                    <q-breadcrumbs-el label="Reports" icon="timeline" />
                    <q-breadcrumbs-el label="" />
                    
                </q-breadcrumbs>
      </div>
     

  <div class="col-xs-12 col-sm-12 col-md-4 col-lg-2 " style="">
         <div class="row">
                <div class="col-xs-12 col-sm-12 col-md-12 col-lg-12" style="">
                  <expenseReportComponent  />
                </div>
                <div class="col-xs-12 col-sm-12 col-md-12 col-lg-12" style="">
                <suppliesReportComponent />
                </div>
                 <div class="col-xs-12 col-sm-12 col-md-12 col-lg-12" style="">
                     <todaysReport />
                </div>
                <div class="col-xs-12 col-sm-12 col-md-12 col-lg-12" style="">
                     <netEarned />
                </div>
               
               

         </div>

    </div>
    <div class="col-xs-12 col-sm-12 col-md-8 col-lg-10" style="">
            <div class="row">
              <div class="col-xs-12 col-sm-4 col-md-4 col-lg-4">
                  <expenseReportCharts />
              </div>
               <div class="col-xs-12 col-sm-4 col-md-4 col-lg-4" >
                 <totalearnedcomponent />
              </div>
              <div class="col-xs-12 col-sm-4 col-md-4 col-lg-4">
              <suppliesCharts />
              </div>
                <div class="col-xs-12 col-sm-12 col-md-12 col-lg-12">
                  <div class="col-xs-12 col-sm-12 col-md-12 col-lg-12" style="text-align:left;padding:10px; font-size : 20px">
                   <strong >Print Net Earned</strong>
                  </div>
                  
                </div>
               
               <div class="col-xs-12 col-sm-10 col-md-6 col-lg-6" style="margin-top : 10px ; text-align:left ;">
                  <q-input dense label="Start Date" v-model="date_start" mask="date" :rules="['date']">
                      <template v-slot:append>
                      <q-icon name="event" class="cursor-pointer">
                      <q-popup-proxy ref="qDateProxy" transition-show="scale" transition-hide="scale">
                        <q-date v-model="date_start">
                         <div class="row items-center justify-end">
                           <q-btn v-close-popup label="Close" color="primary" flat />
                        </div>
                        </q-date>
                        </q-popup-proxy>
                        </q-icon>
                       </template>
                  </q-input>
                  <q-input dense label="End Date" v-model="date_end" mask="date" :rules="['date']">
                      <template v-slot:append>
                      <q-icon name="event" class="cursor-pointer">
                      <q-popup-proxy ref="qDateProxy" transition-show="scale" transition-hide="scale">
                        <q-date v-model="date_end">
                         <div class="row items-center justify-end">
                           <q-btn v-close-popup label="Close" color="primary" flat />
                        </div>
                        </q-date>
                        </q-popup-proxy>
                        </q-icon>
                       </template>
                  </q-input>
                  <q-btn color="primary" size="sm" @click="methods_viewnetearned(date_start,date_end)"  icon="search"  />
                  <div class="col-xs-12 col-sm-12 col-md-6 col-lg-6" v-if="netIncomeObject.length > 0" >
                      <div class="row" style="margin-top : 10px;margin-bottom : 10px">
                        <q-btn color="secondary"  @click="printIncome_event" dense  icon="print"  />
                      </div>
                      <div class="row" style="margin-botom : 10px ; border-bottom : 1px solid grey" v-for="(item,index) in netIncomeObject" :key="index">
                            <div class="col-xs-6 col-sm-6 col-md-6 col-lg-6">
                             <strong> Date :</strong>
                            </div>
                            <div class="col-xs-6 col-sm-6 col-md-6 col-lg-6">
                                 <strong>{{ new Date(item.dates).toString().substr(0,15) }}</strong>
                            </div>
                            <div class="col-xs-6 col-sm-6 col-md-6 col-lg-6">
                              Earned
                            </div>
                            <div class="col-xs-6 col-sm-6 col-md-6 col-lg-6">
                             &#8369; {{item.totalEarned}}
                            </div>

                             <div class="col-xs-6 col-sm-6 col-md-6 col-lg-6">
                              Expenses 
                            </div>
                            <div class="col-xs-6 col-sm-6 col-md-6 col-lg-6">
                             &#8369; {{item.totalExpense}}
                            </div>

                             <div class="col-xs-6 col-sm-6 col-md-6 col-lg-6">
                              Supplies
                            </div>
                            <div class="col-xs-6 col-sm-6 col-md-6 col-lg-6">
                             &#8369;  {{ item.totalSupplies }}
                            </div>
                             <div class="col-xs-6 col-sm-6 col-md-6 col-lg-6">
                              Net Income
                            </div>
                            <div class="col-xs-6 col-sm-6 col-md-6 col-lg-6">
                              &#8369; <strong>{{item.totalNetIncome}}</strong>
                            </div>
                            


                        </div>
                        <div class="row" style="text-align:right">
                                   
                                            <div class="col-xs-6 col-sm-6 col-md-6 col-lg-6">
                                              <strong>Summary</strong>
                                              </div>
                                              <div class="col-xs-6 col-sm-6 col-md-6 col-lg-6">

                                              </div>
                                        
                                      
                                              <div class="col-xs-6 col-sm-6 col-md-6 col-lg-6">
                                                  <strong>Total Earned</strong>
                                              </div>
                                              <div class="col-xs-6 col-sm-6 col-md-6 col-lg-6">
                                                 &#8369;   {{ get_total_earned }}
                                              </div>
                                      
                                          <div class="col-xs-6 col-sm-6 col-md-6 col-lg-6">
                                            <strong>Total Expense</strong>
                                          </div>
                                          <div class="col-xs-6 col-sm-6 col-md-6 col-lg-6">
                                            &#8369;  {{ get_total_expense }}
                                          </div>
                                      

                                          <div class="col-xs-6 col-sm-6 col-md-6 col-lg-6">
                                            <strong>Total Supplies</strong>
                                          </div>
                                          <div class="col-xs-6 col-sm-6 col-md-6 col-lg-6">
                                              &#8369; {{ get_total_supplies }}
                                          </div>
                              


                        </div>

                      
                  </div>
                 
              </div>
               <div class="col-xs-12 col-sm-12 col-md-6 col-lg-6">
                   <netearnedCharts />
                </div>
                 
          
                

                  </div>     
                    
    </div>
         
    <div  id="printIncome" style="font-size: 11px; display:none;">
      
           <table style="width: 200px; font-size: 11px;">
            <tbody>
            <tr>
            <td style="width: 200px; text-align: center; font-weight: bold;">Multiple Exposure</td>
            </tr>
            <tr>
            <td style="width: 200px; text-align: center;">&nbsp;Income Reports</td>
            </tr>
            </tbody>
            </table>
            <table style="width: 299px;">
            <tbody  v-for="(item,index) in netIncomeObject" :key="index">
                <tr>
                    <td style="width: 143px; font-size: 11px;"> Date : </td>
                    <td style="width: 160px; font-size: 11px;">  <strong>{{ new Date(item.dates).toString().substr(0,15) }}</strong></td>
                    
                </tr>
                 <tr>
                    <td style="width: 143px; font-size: 11px;">  Earned : </td>
                    <td style="width: 160px; font-size: 11px;">  &#8369; {{item.totalEarned}} </td>
                    
                </tr>
                <tr>
                    <td style="width: 143px; font-size: 11px;">  Expenses : </td>
                    <td style="width: 160px; font-size: 11px;"> &#8369; {{item.totalExpense}} </td>
                    
                </tr>
              
                  <tr>
                    <td style="width: 143px; font-size: 11px;">  Supplies : </td>
                    <td style="width: 160px; font-size: 11px;"> &#8369;{{  item.totalSupplies }} </td>
                    
                </tr>
                   <tr>
                    <td style="width: 143px; font-size: 11px;">  *****Net Earned : </td>
                    <td style="width: 160px; font-size: 11px;">&#8369;   <strong>{{ item.totalNetIncome }}</strong> </td>
                    
                </tr>
            </tbody>
            </table>
            <table style="width: 299px;">
            <tbody>
                <tr>
                      <td style="width: 138px; font-size: 11px;">&nbsp; Summary</td>
                      <td style="width: 165px; font-size: 11px;">&nbsp;</td>
                </tr>
                 <tr>
                      <td style="width: 138px ; font-size: 11px;">&nbsp;  <strong>*****Total Earned</strong></td>
                      <td style="width: 165px; font-size: 11px;">&nbsp;  &#8369;   {{ get_total_earned }}</td>
                </tr>
                 <tr>
                      <td style="width: 138px; font-size: 11px;">&nbsp; <strong>*****Total Expense</strong> </td>
                      <td style="width: 165px; font-size: 11px;">&nbsp;   &#8369;  {{ get_total_expense }}</td>
                </tr>
                   <tr>
                      <td style="width: 138px;font-size: 11px;">&nbsp; <strong>*****Total Supplies</strong> </td>
                      <td style="width: 165px; font-size: 11px;">&nbsp;   &#8369;  {{ get_total_supplies }}</td>
                </tr>
            </tbody>
            </table>

    </div>
    
  </div>
</template>
<script>



import expenseReportComponent  from "../../components/pos_mutlple_exposure_photgraphy_services/reportComponents/expenseReport.vue"
import suppliesReportComponent  from "../../components/pos_mutlple_exposure_photgraphy_services/reportComponents/suppliesReport.vue"
import todaysReport  from "../../components/pos_mutlple_exposure_photgraphy_services/reportComponents/todaysReport.vue"


import expenseReportCharts  from "../../components/pos_mutlple_exposure_photgraphy_services/reportComponents/expenseReportCharts.vue"
import totalearnedcomponent from "../../components/pos_mutlple_exposure_photgraphy_services/dashboard_component/totalearnedChart.vue"
import netEarned  from "../../components/pos_mutlple_exposure_photgraphy_services/reportComponents/netIncome.vue"
import netearnedCharts  from "../../components/pos_mutlple_exposure_photgraphy_services/reportComponents/netEarnedCharts.vue"
import suppliesCharts  from "../../components/pos_mutlple_exposure_photgraphy_services/reportComponents/suppliesChart.vue"



import { mapState } from 'vuex'
export default {
  name: "report",
  components: {

    suppliesReportComponent ,
    expenseReportComponent,
    todaysReport,

    expenseReportCharts,
    totalearnedcomponent,
    netearnedCharts,
    netEarned,
    suppliesCharts ,
  },
  computed : {
    ...mapState([
      'orderList',
      'suppliesListItem',
      'expensesListItems'
    ]),
      get_total_earned(){
        var total = 0
        this.netIncomeObject.forEach(element => {
            total = total + parseFloat(element.totalNetIncome)
        });
        return total
      },
      get_total_expense(){
        var total = 0
        this.netIncomeObject.forEach(element => {
            total = total + parseFloat(element.totalExpense)
        });
        return total
      },
      get_total_supplies(){
        var total = 0
        this.netIncomeObject.forEach(element => {
            total = total + parseFloat(element.totalSupplies)
        });
        return total
      },

  },

  
  
  data() {
    return {
      date_start : '',
      date_end : '',
      netIncomeObject : [
          
      ]
     
    };
  },
  beforeMount () {
    
  },
  methods: {
     printIncome_event(){
    popup()
        function popup() {
        var divToPrint = document.getElementById('printIncome');
        var popupWin = window.open('', '_blank', 'width=300,height=300');
        popupWin.document.open();
        popupWin.document.write("<html><head><link rel='stylesheet'  href='https://cdnjs.cloudflare.com/ajax/libs/animate.css/4.0.0/animate.min.css' /> <style> @page{margin:0;} table{  font-family: 'Montserrat', sans-serif; }</style> </head><body onload='window.print()'>" + divToPrint.innerHTML + '</html>');
        popupWin.document.close();
        }
    },
   

    methods_viewnetearned(date_start,date_end){
     
    try {
      console.log(date_start)
      console.log(date_end)
      this.$q.loading.show({ message : 'Please wait ....'})
    
       

      
      
     var expense = this.expensesListItems.filter((el)=> ( new Date(date_start).toISOString() <= new Date(el.date_created).toISOString() && new Date(new Date(date_end).setDate(new Date(date_end).getDate() + 1) ).toISOString() >= new Date(el.date_created).toISOString() ))
      var order = this.orderList.filter((el)=>( new Date(date_start).toISOString() <= new Date(el.date_created).toISOString() && new Date(new Date(date_end).setDate(new Date(date_end).getDate() + 1) ).toISOString() >= new Date(el.date_created).toISOString() ))
      var suplies =  this.suppliesListItem.filter((el)=>( new Date(date_start).toISOString() <= new Date(el.date_created).toISOString() && new Date(new Date(date_end).setDate(new Date(date_end).getDate() + 1) ).toISOString() >= new Date(el.date_created).toISOString() ))
  


        var getDaysArray = function(start, end) {
          for(var arr=[],dt=new Date(start); dt<=end; dt.setDate(dt.getDate()+1)){
            arr.push(new Date(dt));
          }
          return arr;
        };

        var daylist = getDaysArray(new Date(date_start),new Date(date_end));
        var temp = []
        for (let index = 0; index < daylist.length; index++) {
          const element_date = daylist[index];
          var payload = {
            dates : element_date,
            totalEarned : 0,
            totalExpense : 0,
            totalSupplies : 0,
            totalNetIncome : 0,
          }
          
          
                //expense
              var init_expense = 0
              var temp_expense = expense.filter((el) =>(new Date(el.date_created).toString().substring(0,15) == new Date(element_date).toString().substring(0,15)))
              temp_expense.forEach(element => {
                      init_expense = init_expense + parseFloat(element.ammount)
              });
           
                payload.totalExpense = parseFloat(init_expense) 
            
                //orders
              var init_orders = 0
              var temp_orders = order.filter((el) =>(new Date(el.date_created).toString().substring(0,15) == new Date(element_date).toString().substring(0,15) ))
              temp_orders.forEach(element => {
                      init_orders = init_orders + parseFloat(element.totalAmmount)
              });
              payload.totalEarned = parseFloat(init_orders)

                //supplies
              var supplies = 0
              var temp_supplies = suplies.filter((el) =>(new Date(el.date_created).toString().substring(0,15) == new Date(element_date).toString().substring(0,15) ))
              temp_supplies.forEach(element => {
                      supplies = parseFloat(supplies) + parseFloat(element.totolPrice)
              });
              payload.totalSupplies = parseFloat(supplies)
              var temporaryexpense = parseFloat(init_expense) + parseFloat(supplies)
              payload.totalNetIncome = parseFloat(init_orders) - parseFloat(temporaryexpense)
              temp.push(payload)

          
        }
        
        this.netIncomeObject = temp
        if (this.netIncomeObject.length <= 0) {

            this.$q.notify({ //put dollor sign(q)
              message: `There is no item show!`,
              timeout: 3000, // in milliseconds; 0 means no timeout
              color: 'red',
              textColor: 'white', // if default 'white' doesn't fit
             icon: 'error', //or  avatar: 'statics/boy-avatar.png',
             position: 'bottom', // 'top', 'left', 'bottom-left' etc.
            })

            
            
        }



      
      
      
      // 'orderList'
      // 'suppliesListItem',
      // 'expensesListItems'
    
         this.$q.loading.hide()
    
    } catch (error) {
        console.log(error)
          setTimeout(() => {
         this.$q.loading.hide()
     }, 3000);
    }
    
      
    },

        
  }
  
    

};
</script>
<style lang="scss" >
.reports_earned {
  font-size: 20px;
  font-weight: 800;
  text-align: left;
}
.reports_subtitle {
  text-align: left;
}
</style>