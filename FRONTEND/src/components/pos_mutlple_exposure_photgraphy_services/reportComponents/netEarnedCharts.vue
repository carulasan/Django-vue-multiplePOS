<template>
     <div class="row">
         <div class="col-xs-12 col-sm-12 col-md-12 col-lg-12 "  style="text-align:left; padding : 10px ; border-radius:  10px;">
            <q-select v-model="model_year" :options="year_option"  label="Select a year"  dense />
            <q-btn color="primary" flat dense  style="margin-bottom:10px; margin-top: 10px" icon="search"  @click="search_year(model_year)" />
              <canvas id="myChartNetEarned"  class="shadow-1 chartjs-render-monitor" style="width : 100% ; border-radius:  10px; " height="300"></canvas>
         </div>
          
     </div>
    
</template>
<script>
import { mapGetters } from 'vuex'
import { mapState } from 'vuex'

export default {
    name: "netearnedCharts",
     computed : {
         ...mapGetters([
            'get_expense_information',
        ]),
        ...mapState([
             'expensesListItems',
                'orderList',
                'suppliesListItem',
        ])
    },
    data (){
        return {
            year_option : [],
            model_year : '',
        }
    },
    methods : {
      async  search_year(model_year){

            if (model_year.length <= 0) {
                alert('Please Select a year')
                return
            }
               var month =  ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun','Jul','Aug','Sep','Oct','Nov','Dec']
        var lastyear = model_year
           

      //getNetIncome
     var expense = await this.expensesListItems.filter((el)=> (new Date(el.date_created).getFullYear()  == lastyear) )
      var order = await this.orderList.filter((el)=> (new Date(el.date_created).getFullYear()  == lastyear) )
      var suplies =  await this.suppliesListItem.filter((el)=> (new Date(el.date_created).getFullYear()  == lastyear) )
    


        
       var expenseExpense = []
       var total_permonth = 0
       for (let index = 0; index < month.length; index++) {
            const element = month[index];
            var bymonth = expense.filter((el)=>( month[new Date(el.date_created).getMonth() ] == element ))
            bymonth.forEach(element => {
                total_permonth = total_permonth + parseFloat(element.ammount)
            });
            
            expenseExpense.push(total_permonth)
            total_permonth = 0    
        }
       

       var orderEarned = []
       var totalEarnedOrder = 0
       for (let index = 0; index < month.length; index++) {
            const element = month[index];
            var bymonth_order =  await order.filter((el)=>( month[new Date(el.date_created).getMonth() ] == element ))
            await   bymonth_order.forEach(element => {
                totalEarnedOrder = totalEarnedOrder + parseFloat(element.totalAmmount)
            });
            
            orderEarned.push(totalEarnedOrder)
            totalEarnedOrder = 0    
        }

        var supliesEarned = []
       var totalEarnedsuplies = 0
       for (let index = 0; index < month.length; index++) {
            const element = month[index];
            var bymonth_suplies = await suplies.filter((el)=>( month[new Date(el.date_created).getMonth() ] == element ))
            await bymonth_suplies.forEach(element => {
                totalEarnedsuplies = totalEarnedsuplies + parseFloat(element.totolPrice)
            });
            
            supliesEarned.push(totalEarnedsuplies)
            totalEarnedsuplies = 0    
        }
        // expenseExpense
        // orderEarned
        // supliesEarned
       
        var netIncome_collection = []
        for (let index = 0; index < month.length; index++) {
            var temp = parseFloat(expenseExpense[index]) + parseFloat(supliesEarned[index])
            var init_count = parseFloat(orderEarned[index]) - temp 
            netIncome_collection.push(init_count)
        }

        // var count = this.getters_getOrderByYears.length - 1
        //  var monthly_earned = [100,200,100,30,30,540,50,90,71,50,30,3]
        
        var monthly_earned = netIncome_collection;
        var ctx = document.getElementById('myChartNetEarned').getContext('2d');
/* eslint-disable */  new Chart(ctx, { 
    type: 'line',
    data: {
        labels: ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun','Jul','Aug','Sep','Oct','Nov','Dec'],
        datasets: [{
            label: `Net Earned : Year ${lastyear}`,
            data: monthly_earned,
            backgroundColor: window.chartColors.green,
            borderColor:window.chartColors.green,
            borderWidth: 1
        }]
    },
    options: {
        	responsive: true,
				title: {
					display: true,
					text: 'Net Income'
				},
				tooltips: {
					mode: 'index',
					intersect: false,
				},
				hover: {
					mode: 'nearest',
					intersect: true
				},
				scales: {
					xAxes: [{
						display: true,
						scaleLabel: {
							display: true,
							labelString: 'Month'
						}
					}],
					yAxes: [{
						display: true,
						scaleLabel: {
							display: true,
							labelString: 'Value'
						}
					}]
				}
    }
    });




        },
    },
    async mounted (){
        var yearstart  = new Date(this.orderList[0].date_created).getFullYear() 
        var yearend  = new Date(this.orderList[this.orderList.length - 1].date_created).getFullYear()
       
        var arrayYear = []
        for (let year = yearstart; year <= yearend; year++) {
            const element = year
            arrayYear.push(element)         
        }
        this.year_option  = arrayYear
        var month =  ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun','Jul','Aug','Sep','Oct','Nov','Dec']
        var lastyear = arrayYear[arrayYear.length - 1]

        
     
      //getNetIncome
     var expense = await this.expensesListItems.filter((el)=> (new Date(el.date_created).getFullYear()  == lastyear) )
      var order = await this.orderList.filter((el)=> (new Date(el.date_created).getFullYear()  == lastyear) )
      var suplies = await  this.suppliesListItem.filter((el)=> (new Date(el.date_created).getFullYear()  == lastyear) )
    


        
       var expenseExpense = []
       var total_permonth = 0
       for (let index = 0; index < month.length; index++) {
            const element = month[index];
            var bymonth = expense.filter((el)=>( month[new Date(el.date_created).getMonth() ] == element ))
            bymonth.forEach(element => {
                total_permonth = total_permonth + parseFloat(element.ammount)
            });
            
            expenseExpense.push(total_permonth)
            total_permonth = 0    
        }
       

       var orderEarned = []
       var totalEarnedOrder = 0
       for (let index = 0; index < month.length; index++) {
            const element = month[index];
            var bymonth = await order.filter((el)=>( month[new Date(el.date_created).getMonth() ] == element ))
            await bymonth.forEach(element => {
                totalEarnedOrder = totalEarnedOrder + parseFloat(element.totalAmmount)
            });
            
            orderEarned.push(totalEarnedOrder)
            totalEarnedOrder = 0    
        }

        var supliesEarned = []
       var totalEarnedsuplies = 0
       for (let index = 0; index < month.length; index++) {
            const element = month[index];
            var bymonth = await suplies.filter((el)=>( month[new Date(el.date_created).getMonth() ] == element ))
           await  bymonth.forEach(element => {
                totalEarnedsuplies = totalEarnedsuplies + parseFloat(element.totolPrice)
            });
            
            supliesEarned.push(totalEarnedsuplies)
            totalEarnedsuplies = 0    
        }
        // expenseExpense
        // orderEarned
        // supliesEarned
       
        var netIncome_collection = []
        for (let index = 0; index < month.length; index++) {
            var temp = parseFloat(expenseExpense[index]) + parseFloat(supliesEarned[index])
            var init_count = parseFloat(orderEarned[index]) - temp 
            netIncome_collection.push(init_count)
        }

        // var count = this.getters_getOrderByYears.length - 1
        //  var monthly_earned = [100,200,100,30,30,540,50,90,71,50,30,3]
        
        var monthly_earned = netIncome_collection;
        var ctx = document.getElementById('myChartNetEarned').getContext('2d');
/* eslint-disable */  new Chart(ctx, { 
    type: 'line',
    data: {
        labels: ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun','Jul','Aug','Sep','Oct','Nov','Dec'],
        datasets: [{
            fill :false,
            label: `Net Earned : Year ${lastyear}`,
           
            backgroundColor: window.chartColors.green,
            borderColor:window.chartColors.green,
           
            borderDash : [5,5],
             data: monthly_earned,
        }]
    },
    options: {
       responsive: true,
				title: {
					display: true,
					text: 'Net Income'
				},
				tooltips: {
					mode: 'index',
					intersect: false,
				},
				hover: {
					mode: 'nearest',
					intersect: true
				},
				scales: {
					xAxes: [{
						display: true,
						scaleLabel: {
							display: true,
							labelString: 'Month'
						}
					}],
					yAxes: [{
						display: true,
						scaleLabel: {
							display: true,
							labelString: 'Value'
						}
					}]
				}
    }
    
    });

}

}
</script>
<style lang="scss" >
</style>