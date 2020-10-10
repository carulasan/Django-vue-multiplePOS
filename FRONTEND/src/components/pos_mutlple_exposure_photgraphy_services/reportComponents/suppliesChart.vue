<template>
     <div class="row">
         <div class="col-xs-12 col-sm-12 col-md-12 col-lg-12 "  style="text-align:left; padding : 10px ; border-radius:  10px;">
            <q-select v-model="model_year" :options="year_option"  label="Select a year"  dense />
            <q-btn color="primary"  dense flat style="margin-bottom:10px; margin-top: 10px" icon="search"  @click="search_year(model_year)" />
              <canvas id="suppliesChart"  class="shadow-1" style="width : 100% ; border-radius:  10px; " height="300"></canvas>
         </div>
     </div>
</template>
<script>
import { mapGetters } from 'vuex'
import { mapState } from 'vuex'

export default {
    name: "expenseReportCharts",
     computed : {
         ...mapGetters([
            'get_expense_information',
        ]),
        ...mapState(
            [
                'suppliesListItem',
            ]
        )
    },
    data (){
        return {
            year_option : [],
            model_year : '',
        }
    },
    methods : {
        search_year(model_year){

            if (model_year.length <= 0 ) {
                alert('Please Select a Year!')
                return
            }
               var month =  ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun','Jul','Aug','Sep','Oct','Nov','Dec']
        var lastyear = model_year
        var allEarnedByYear = this.suppliesListItem.filter((el)=>(new Date(el.date_created).getFullYear()  == lastyear))
       var earnedbyMonth = []
       var total_permonth = 1
       for (let index = 0; index < month.length; index++) {
            const element = month[index];
            var bymonth = allEarnedByYear.filter((el)=>( month[new Date(el.date_created).getMonth() ] == element ))
            bymonth.forEach(element => {
                total_permonth = total_permonth + parseFloat(element.totolPrice)
            });
            
            earnedbyMonth.push(total_permonth)
            total_permonth = 0    
        }
       

        // var count = this.getters_getOrderByYears.length - 1
        //  var monthly_earned = [100,200,100,30,30,540,50,90,71,50,30,3]
        var monthly_earned = earnedbyMonth;
        var ctx = document.getElementById('suppliesChart').getContext('2d');
/* eslint-disable */  new Chart(ctx, { 
    type: 'bar',
    data: {
        labels: ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun','Jul','Aug','Sep','Oct','Nov','Dec'],
        datasets: [{
            label: `Monthly Expenses : Year ${lastyear}`,
            data: monthly_earned,
            backgroundColor: [
                'rgba(255, 99, 132, 0.2)',
                'rgba(54, 162, 235, 0.2)',
                'rgba(255, 206, 86, 0.2)',
                'rgba(75, 192, 192, 0.2)',
                'rgba(153, 102, 255, 0.2)',
                'rgba(255, 159, 64, 0.2)',
                'rgba(54, 162, 235, 0.2)',
                'rgba(153, 102, 255, 0.2)',
                'rgba(255, 99, 132, 0.2)',
                'rgba(153, 102, 255, 0.2)',
                'rgba(54, 162, 235, 0.2)',
                'rgba(255, 99, 132, 1)',
            ],
            borderColor: [
                'rgba(255, 99, 132, 1)',
                'rgba(54, 162, 235, 1)',
                'rgba(255, 206, 86, 1)',
                'rgba(75, 192, 192, 1)',
                'rgba(153, 102, 255, 1)',
                'rgba(255, 159, 64, 1)',
                'rgba(255, 99, 132, 0.2)',
                'rgba(54, 162, 235, 0.2)',
                'rgba(255, 206, 86, 0.2)',
                'rgba(75, 192, 192, 0.2)',
                'rgba(153, 102, 255, 0.2)',
                'rgba(255, 159, 64, 0.2)',
                'rgba(54, 162, 235, 0.2)',
                
            ],
            borderWidth: 1
        }]
    },
    options: {
        scales: {
            yAxes: [{
                ticks: {
                    beginAtZero: true
                }
            }]
        }
    }
    });




        },
    },
    mounted (){
        var yearstart  = new Date(this.suppliesListItem[0].date_created).getFullYear() 
        var yearend  = new Date(this.suppliesListItem[this.suppliesListItem.length - 1].date_created).getFullYear()
       
        var arrayYear = []
        for (let year = yearstart; year <= yearend; year++) {
            const element = year
            arrayYear.push(element)         
        }
        this.year_option  = arrayYear
        var month =  ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun','Jul','Aug','Sep','Oct','Nov','Dec']
        var lastyear = arrayYear[arrayYear.length - 1]
        var allEarnedByYear = this.suppliesListItem.filter((el)=>(new Date(el.date_created).getFullYear()  == lastyear))
       var earnedbyMonth = []
       var total_permonth = 1
       for (let index = 0; index < month.length; index++) {
            const element = month[index];
            var bymonth = allEarnedByYear.filter((el)=>( month[new Date(el.date_created).getMonth() ] == element ))
            bymonth.forEach(element => {
                total_permonth = total_permonth + parseFloat(element.totolPrice)
            });
            
            earnedbyMonth.push(total_permonth)
            total_permonth = 0    
        }
       

        // var count = this.getters_getOrderByYears.length - 1
        //  var monthly_earned = [100,200,100,30,30,540,50,90,71,50,30,3]
        
        var monthly_earned = earnedbyMonth;
        var ctx = document.getElementById('suppliesChart').getContext('2d');
/* eslint-disable */  new Chart(ctx, { 
    type: 'bar',
    data: {
        labels: ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun','Jul','Aug','Sep','Oct','Nov','Dec'],
        datasets: [{
            label: `Monthly Supplies Expense : Year ${lastyear}`,
            data: monthly_earned,
            backgroundColor: [
                'rgba(255, 99, 132, 0.2)',
                'rgba(54, 162, 235, 0.2)',
                'rgba(255, 206, 86, 0.2)',
                'rgba(75, 192, 192, 0.2)',
                'rgba(153, 102, 255, 0.2)',
                'rgba(255, 159, 64, 0.2)',
                'rgba(54, 162, 235, 0.2)',
                'rgba(153, 102, 255, 0.2)',
                'rgba(255, 99, 132, 0.2)',
                'rgba(153, 102, 255, 0.2)',
                'rgba(54, 162, 235, 0.2)',
                'rgba(255, 99, 132, 1)',
            ],
            borderColor: [
                'rgba(255, 99, 132, 1)',
                'rgba(54, 162, 235, 1)',
                'rgba(255, 206, 86, 1)',
                'rgba(75, 192, 192, 1)',
                'rgba(153, 102, 255, 1)',
                'rgba(255, 159, 64, 1)',
                'rgba(255, 99, 132, 0.2)',
                'rgba(54, 162, 235, 0.2)',
                'rgba(255, 206, 86, 0.2)',
                'rgba(75, 192, 192, 0.2)',
                'rgba(153, 102, 255, 0.2)',
                'rgba(255, 159, 64, 0.2)',
                'rgba(54, 162, 235, 0.2)',
                
            ],
            borderWidth: 1
        }]
    },
    options: {
        scales: {
            yAxes: [{
                ticks: {
                    beginAtZero: true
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