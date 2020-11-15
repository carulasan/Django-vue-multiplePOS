<template>
     <div>
         <div class="row">
         
            <div class="col-xs-12 col-sm-12 col-md-12 col-lg-12 animate__animated animate__fadeIn " style="padding : 10px ; border-radius:  10px;">
                <div class="row">
                    <div class="col-xs-12 col-sm-12 col-md-12 col-lg-12">
                    
                    
                   <q-select v-model="model_chart"  dense :options="years_collect" label="Select a Year"  /> 
                    </div>
                     <div class="col-xs-12 col-sm-4 col-md-4 col-lg-4" style="text-align:left;">
                         <q-btn  style="margin-bottom:10px; margin-top: 10px" color="primary" flat dense icon="search" @click="search_by_year(model_chart)"    />
                    </div> 


                </div>
                <canvas id="totalearnedchart"  class="shadow-1" style="width : 100% ; border-radius:  10px; " height="300"></canvas>
                
              </div>
            </div>
           

         </div>
     
</template>
<script>



import { mapGetters } from 'vuex';

import { mapState } from 'vuex';
import axios from "axios";
import { mapActions } from 'vuex';



export default {
    name: "pendingChart",
    data() {
        return {
            model_chart: '',
            years_collect : [],
        }
    },
  
    computed: {
        ...mapGetters([
            
             'getters_getOrderByYears'
        ]),
         ...mapState([
            'instance',
            'global_hostname',
            'config',
            'years_collection',
            'state_monthly_earned'
        ]),
        

    },
    methods : {
        ...mapActions([
            'actions_get_user_logs', //also supports payload `this.nameOfAction(amount)` 
        ]),
        search_by_year(selected_year){

            try {
                
                 if (selected_year.length <= 0) {
                                
                                alert('Please select a year!')
                                return
                            }
                        // for chart dashboard
                        var month = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun','Jul','Aug','Sep','Oct','Nov','Dec']
                    
                        var earnedByMonth = []
                        var temp_data =  this.getters_getOrderByYears.filter((el)=> (new Date(el.date_created).getFullYear() == parseInt(selected_year)))
                        //compute earend  
                        for (let index = 0; index < month.length; index++) {
                            const element = month[index];
                            var total = 0
                        var temp = temp_data.filter((el)=>(month[new Date(el.date_created).getMonth()]  ==  element) )
                            temp.forEach((info)=>{
                                    total = total + parseFloat(info.totalAmmount)
                            })
                            earnedByMonth.push(total)
                            
                        }

                    



                        
                            var monthly_earned = earnedByMonth
                            var ctx = document.getElementById('totalearnedchart').getContext('2d');
                    /* eslint-disable */  new Chart(ctx, { 
                        
                        type: 'bar',
                        data: {
                            labels: ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun','Jul','Aug','Sep','Oct','Nov','Dec'],
                            datasets: [{
                                label: 'Monthly Earned',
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
                    
            } catch (error) {
                this.$q.notify({ //put dollor sign(q)
                    message: `Something went wrong!`,
                    timeout: 3000, // in milliseconds; 0 means no timeout
                    color: 'red',
                    textColor: 'white', // if default 'white' doesn't fit
                 icon: 'error', //or  avatar: 'statics/boy-avatar.png',
                 position: 'top', // 'top', 'left', 'bottom-left' etc.
                    })
                
                
                console.log(error)
            }
                           

        },
        function_delete_activities(id){
            axios.delete(`${this.global_hostname}/api/userLogs/${id}/`,this.config)
            .then(res => {
                console.log(res)

            })
            .catch(err => {
                console.error(err); 
            })
        },
            clear_activities(){

                if (this.instance[0].is_superuser == true) {
                      
                        this.$q.dialog({
                            title: 'Confirm - Clear all system activities.',
                            message: 'Would you like to continue?',
                            cancel: true,
                            persistent: true
                            }).onOk(() => {

                                    for (let index = 0; index < this.getters_user_logs.length; index++) {
                                        const element = this.getters_user_logs[index];
                                        this.function_delete_activities(element.id)
                                        if (index == this.getters_user_logs.length - 1) {
                                            
                                            this.$q.notify({ //put dollor sign(q)
                                                 message: `Clear Activities Successfull!`,
                                                 timeout: 3000, // in milliseconds; 0 means no timeout
                                                color: 'primary',
                                                textColor: 'white', // if default 'white' doesn't fit
                                                icon: 'check', //or  avatar: 'statics/boy-avatar.png',
                                                position: 'top', // 'top', 'left', 'bottom-left' etc.
                                            })
                                            setTimeout(() =>  { this.actions_get_user_logs() },2000)
                                            
                                        }
                                        
                                    }
                            }).onOk(() => {
                             }).onCancel(() => {
                             }).onDismiss(() => {
                        })
                        
                    
                } else{
                    alert('You are unable to clear activities!')
                    return
                }
            }
    },
 async mounted () {
        
    var yearstart =  await parseInt(new Date(this.getters_getOrderByYears[0].date_created).getFullYear())
     var yearend =  await parseInt(new Date(this.getters_getOrderByYears[this.getters_getOrderByYears.length-1].date_created).getFullYear())
    
     var years = []
     //getyears
     for (let index = yearstart; index <=yearend; index++) {
        const element = index
        years.push(element)
     }
      var distictYears = [...new Set(years)]
      this.years_collect = distictYears
      
     
     // for chart dashboard
     var month = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun','Jul','Aug','Sep','Oct','Nov','Dec']
   
     var earnedByMonth = []
    var temp_data =  this.getters_getOrderByYears.filter((el)=> (new Date(el.date_created).getFullYear() == this.years_collect[this.years_collect.length -1]))
     //compute earend  
    for (let index = 0; index < month.length; index++) {
        const element = month[index];
        var total = 0
       var temp = temp_data.filter((el)=>(month[new Date(el.date_created).getMonth()]  ==  element) )
        temp.forEach((info)=>{
                total = total + parseFloat(info.totalAmmount)
        })
        earnedByMonth.push(total)
        
    }

  
       
        var monthly_earned = earnedByMonth
        var ctx = document.getElementById('totalearnedchart').getContext('2d');
/* eslint-disable */  new Chart(ctx, { 
    
    type: 'bar',
    data: {
        labels: ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun','Jul','Aug','Sep','Oct','Nov','Dec'],
        datasets: [{
            label: 'Monthly Earned',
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
.descrip_dash{

    text-align: left;
}
</style>