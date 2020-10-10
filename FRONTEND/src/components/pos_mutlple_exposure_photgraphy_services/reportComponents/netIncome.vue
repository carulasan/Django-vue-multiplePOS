<template>
  <div class="row" style="padding : 10px">
      <div class="col-xs-12 col-sm-12 col-md-12 col-lg-12 myitem " style="border-radius:  10px; background-color:whitesmoke" >  
         
         
          <q-item   dense class="employees_account_item" style="margin:10px"> 
             <div class="row" style="margin:auto;">
                  <div class="col-xs-12 col-sm-12 col-md-12 col-lg-12" >
                       <q-btn color="primary"  size="md"  flat  icon="science" label="Net Earned"  />
                        <img src="https://img.icons8.com/clouds/100/000000/peso-symbol.png" width="30"/>
                  </div>
                    <div class="col-xs-12 col-sm-12 col-md-12 col-lg-12">
                         <q-item-label class="employeename" style="text-align :center">&#8369;{{ netIncome }}</q-item-label>
                        <q-item-label caption style="text-align :center"><small>Todays's Net Earned</small>
                         <q-tooltip >
                            The Total Earned - The xpenses - The Supplies total = Net Earned
                        </q-tooltip></q-item-label>
                  </div>
              </div>
          </q-item>
          

      </div>
  </div>
</template>
<script>

import { mapGetters } from 'vuex'
export default {
    name: "netIncome",
    computed : {
         ...mapGetters([
                'getters_today_sales',
                'get_earned_today',
                'get_supplier_today',
                'get_expense_information_todays_expense'
        ]),
        get_earned_today(){
            var count = 0
            this.getters_today_sales.forEach(element => {
                count = count + parseFloat(element.totalAmmount)
            });
                  return count
            },
        
    },
    data () {
        return {
            netIncome : 0,
        }

    },
    methods : {
        

    },
    mounted (){
        

    
        var expense = parseInt(this.get_supplier_today) + parseInt(this.get_expense_information_todays_expense)
       
        this.netIncome = parseInt(this.get_earned_today) -  parseInt(expense) 
        
        
       

    },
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