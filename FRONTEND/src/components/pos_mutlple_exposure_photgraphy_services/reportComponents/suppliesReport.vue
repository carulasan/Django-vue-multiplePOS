<template>
  <div class="row" style="padding : 10px">
      <div class="col-xs-12 col-sm-12 col-md-12 col-lg-12 myitem shadow-1" style="border-radius:  10px;" >  
          <q-btn color="secondary" size="md"   @click="dialog_expense = true" flat  icon="support_agent"  label="Supplies Report"  />
          <q-item @click="dialog_expense = true" clickable  dense class="employees_account_item" style="margin:10px">
              <div class="row" style="margin:auto;">
                  <div class="col-xs-12 col-sm-12 col-md-12 col-lg-12">
                         <img src="https://img.icons8.com/clouds/100/000000/peso-symbol.png" width="30"/>
                  </div>
                    <div class="col-xs-12 col-sm-12 col-md-12 col-lg-12">
                         <q-item-label class="employeename" style="text-align :center">&#8369;{{ get_supplier_today }}</q-item-label>
                        <q-item-label caption style="text-align :center"><small>Today's Supplies Total</small> </q-item-label>
                  </div>
              </div>
    
          
          </q-item>
      </div>
      <q-dialog full-width full-height v-model="dialog_expense" persistent>
          <q-card>
              <q-bar style="position : sticky" dark class="bg-secondary text-white">
                  <q-btn dense flat round icon="close"   v-close-popup color="white" />
                  <div class="col text-center text-weight-bold">
                     Supplies Report 
                   
                  </div>
              </q-bar>

   
              <q-card-section>
                  <div class="row" >
                      <div class="col-xs-12 col-sm-12 col-md-6 col-lg-8" style="padding : 20px; margin:auto;">
                            <div class="col-xs-12 col-sm-12 col-md-12 col-lg-12" style="text-align:center;padding:10px; font-size : 20px">
                               <q-item  dense class="employees_account_item" style="margin:10px">
              <q-item-section top avatar>
                      <img src="https://img.icons8.com/clouds/100/000000/peso-symbol.png" width="30"/>
              </q-item-section>
              <q-item-section>
                       <q-item-label class="employeename">&#8369;{{ get_supplier_today }}</q-item-label>
                        <q-item-label caption style="text-align :left"><small>Today's Supplies Total</small> </q-item-label>
               </q-item-section>
          
          </q-item>
                            </div>
                            
                            <div class="col-xs-12 col-sm-12 col-md-12 col-lg-12" style="text-align:center;padding:10px; font-size : 20px">
                                Supplies Item
                           </div> 
                      
                        
                        <div class="col-xs-12 col-sm-12 col-md-12 col-lg-12" style="padding:5px">
                            <q-input  label="Start Date" v-model="date_start" mask="date" :rules="['date']">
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
                            </div>
                            <div class="col-xs-12 col-sm-12 col-md-12 col-lg-12" style="padding:5px">
                            <q-input label="End Date" v-model="date_end" mask="date" :rules="['date']">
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
                        </div>
                        <q-btn color="secondary" @click="search_by_date(date_start,date_end)" size="sm" icon="search" label="Search" dense rounded   />
                        

                           <div class="row">
                                
                                
                                <div class="col-xs-12 col-sm-12 col-md-8 col-lg-8" style="margin-top:20px">
                                    <q-table style="border-radius:  10px;"    :filter="filter" class="animate__animated animate__fadeIn shadow-1"  :selected.sync="selected"  :data="data" :columns="column" row-key="id">
                                        <template v-slot:top-right>
                                            <q-btn color="primary" @click="view_all" size="sm" style="margin-right : 30px"  label="view All Expense" />
                                            <q-input borderless dense debounce="300" v-model="filter" placeholder="Search">
                                                    <template v-slot:append>
                                                        <q-icon name="search" />
                                                    </template>
                                                </q-input>
                                            </template>
                                        <template v-slot:body="props">
                                            <q-tr :props="props" style="cursor :pointer ;">
                                                  <q-td  key="id" :props="props">
                                                        <q-btn color="grey" v-if="access_delete == true" rounded flat icon="delete"  @click="delete_expense(props.row.id)" />
                                                        
                                                </q-td> 
                                                <q-td key="productName" :props="props">
                                                        {{ props.row.productName }}
                                                </q-td> 
                                                <q-td key="unit" :props="props">
                                                        {{ props.row.unit }}
                                                </q-td> 
                                                 <q-td key="price" :props="props">
                                                        {{ props.row.price }}
                                                </q-td> 
                                                  <q-td key="quantity" :props="props">
                                                        {{ props.row.quantity }}
                                                </q-td> 
                                                <q-td key="totolPrice" :props="props">
                                                        {{ props.row.totolPrice }}
                                                </q-td>
                                                
                                                    <q-td key="date_created" :props="props">
                                                            <q-badge color="secondary" :label="new Date(props.row.date_created).toString().substr(0,15)" />
                                                </q-td> 
                                                <q-td key="date_created" :props="props">
                                                        {{ props.row.enteredBy }}
                                                </q-td>            
                                            </q-tr>
                                            
                                            </template>
                                    </q-table>
                                </div>

                                <div class="col-xs-12 col-sm-12 col-md-4 col-lg-4 " >
                                    
                                    <div class="col-xs-12 col-sm-12 col-md-12 col-lg-12 " style="text-align:center;padding:10px; font-size : 20px ;" >
                                        Supplies Total Summary
                                        <div>
                                             <q-btn color="secondary" dense size="sm" @click="printSummary" v-if="expenseTotal.length > 0" icon="print" label="print"  />
                                                 <span v-if="expenseTotal.length <=0"><small>To view total summary please select date start and date end and click search button.</small></span>
                                        </div>
                                        <div  v-if="expenseTotal.length <=0" style="margin-top : 10px">
                                            There is no item show!.
                                        </div>
                                    </div>
                                   <div v-if="expenseTotal.length > 0">

                                    <q-item :key="index" v-for="(item,index) in expenseTotal">
                                        <q-item-section>
                                            <q-item-label>&#8369; <strong> {{item.amount }}</strong></q-item-label>
                                            
                                        </q-item-section>
                                        <q-item-section side>
                                            <q-item-label caption>{{ item.date_created }}</q-item-label>
                                        </q-item-section>
                                    </q-item>
                                    <q-item  v-if="expenseTotal.length > 0">
                                        <q-item-section>
                                            <q-item-label> <strong> Total </strong></q-item-label>
                                            
                                        </q-item-section>
                                        <q-item-section side>
                                            <q-item-label caption>&#8369; <strong>{{ computed_total_expense }}</strong></q-item-label>
                                        </q-item-section>
                                    </q-item>

                                    

                                   </div>
                                    
                                     

                                      <div  id="printSummary" class="printSummary">
                                          <table style="width: 200px; font-size: 12px;" >
                                            <tbody>
                                            <tr>
                                            <td style="width: 321px; text-align: center; font-weight: bold;">Supplies Total Summary</td>
                                            </tr>
                                            </tbody>
                                            </table>
                                            <table style="width: 321px; font-size: 12px;">
                                            <tbody>
                                            <tr  :key="index" v-for="(item,index) in expenseTotal">
                                                    <td style="width: 97px;">&nbsp;  &#8369; {{ item.amount }}</td>
                                                    <td style="width: 108px;">&nbsp; {{ item.date_created  }}</td>
                                            </tr>
                                                    <tr >
                                                            <td style="width: 97px;">&nbsp; Total</td>
                                                            <td style="width: 108px;">&nbsp;   &#8369; {{ computed_total_expense  }}</td>
                                                    </tr>
                                            </tbody>
                                         </table>

                                      </div>
                                    
                                    
                                </div>  

                           </div>
                          
                      </div>
                      
                  </div>
               
              </q-card-section>
              
          </q-card>
      </q-dialog>
      
  </div>
</template>
<script>

import { mapActions, mapGetters, mapState } from 'vuex'

import axios from 'axios' 




export default {
    name: "expenseReport",
    computed : {
         ...mapGetters([
            'get_supplierInformation_information',
            'get_supplier_today',
            'getters_instance_access_level'
            
        ]),
        ...mapState(['global_hostname','config']),
        computed_total_expense(){
            var total = 0
            this.expenseTotal.forEach((el) =>{
               
                total = total + parseFloat(el.amount)
            })
            return total
        }
    },

    data () {
        return {
            access_delete : false,
            date_start : '',
            date_end : '',
            expenseTotal : [],
            dialog_expense : false,
            filter : '',
            selected : [],
            column: [
                 { 

                 name: "id", label: "Action", field: "id" ,sortable: true,  align: "right"
                    
                },
                 { 

                 name: "productName", label: "ProductName", field: "productName" ,sortable: true,  align: "right"
                    
                },
                 { 

                 name: "unit", label: "Unit", field: "unit" ,sortable: true,  align: "right"
                    
                },
                 { 

                 name: "price", label: "Price", field: "price" ,sortable: true,  align: "right"
                    
                },
                 { 

                 name: "quantity", label: "quantity", field: "quantity" ,sortable: true,  align: "right"
                    
                },
                { 

                 name: "totolPrice", label: "Total Price", field: "totolPrice" ,sortable: true,  align: "right"
                    
                },
                 { 

                 name: "date_created", label: "date_created", field: "date_created" ,sortable: true,  align: "right"
                    
                },
                  { 

                 name: "enteredBy", label: "enteredBy", field: "enteredBy" ,sortable: true,  align: "right"
                    
                },
            ],
            data : [
                    
            ]
          
        }

    },
    methods : {
         printSummary(){
            popup()
                function popup() {
                var divToPrint = document.getElementById('printSummary');
                var popupWin = window.open('', '_blank', 'width=300,height=300');
                popupWin.document.open();
                popupWin.document.write("<html><head><link rel='stylesheet'  href='https://cdnjs.cloudflare.com/ajax/libs/animate.css/4.0.0/animate.min.css' /> <style> @page{margin:0;} table{  font-family: 'Montserrat', sans-serif; }</style> </head><body onload='window.print()'>" + divToPrint.innerHTML + '</html>');
                popupWin.document.close();
                }
        },
        ...mapActions(['action_get_supplies','action_get_suppliesItems']),
         delete_expense(id){

            this.$q.dialog({
                title: 'Confirm',
                message: 'Would you like to Delete this record?',
                cancel: true,
                persistent: true
                }).onOk( async () => {
                        
                await axios.delete(`${this.global_hostname}/api/SupplyItems/${id}/`,this.config)
               
                    this.$q.notify({ //put dollor sign(q)
                       message: `Successfully Deleted!`,
                       timeout: 3000, // in milliseconds; 0 means no timeout
                      color: 'green',
                      textColor: 'white', // if default 'white' doesn't fit
                      icon: 'check', //or  avatar: 'statics/boy-avatar.png',
                      position: 'top-right', // 'top', 'left', 'bottom-left' etc.
                    })

                        
               
                 this.$q.loading.show()
                   await this.action_get_supplies()
                   
                      await  this.action_get_suppliesItems()
                        setTimeout(() => {
                                if (this.date_start.length > 0 && this.date_end.length > 0) {
                                    this.search_by_date(this.date_start,this.date_end)
                            }
               
                    
                     
                     this.$q.loading.hide()
                 }, 1000);

            
             
               
          }).onOk(() => {
           }).onCancel(() => {
           }).onDismiss(() => {
        })



        },

            view_all(){
                this.data = this.get_supplierInformation_information
            },
            search_by_date(date_start,date_end){
               try {
                   
                    if (date_start.length <=0) {
                    alert('Please Enter Start Date!')
                      return
                    }
                    if (date_end.length <=0) {
                        alert('Please Enter End Date!')
                        return
                    }
                var temp =  this.get_supplierInformation_information

     
       
        

                this.data = temp.filter((element) =>  ( new Date(date_start).toISOString() <= new Date(element.date_created).toISOString() && new Date(new Date(date_end).setDate(new Date(date_end).getDate() + 1) ).toISOString() >= new Date(element.date_created).toISOString() ))
                 var collection_date = []

                // var total = 0
                
                for (let index = 0; index <  this.data.length; index++) {
                    const element =  this.data[index];
                     collection_date.push(new Date(element.date_created).toString().substring(0,15) )
                }
                var collection = [...new Set(collection_date)]
             
                
                var temp_perday  = []
                
                for (let index = 0; index < collection.length; index++) {
                    const element = collection[index];
                    var temptotal = 0
                    
                    var recordperdate = this.data.filter((el)=>(new Date(el.date_created).toString().substring(0,15) ==  element))
                    recordperdate.forEach(element2 => {
                        temptotal = temptotal + parseFloat(element2.totolPrice)
                    });
                    
                    temp_perday.push({date_created : element , amount : temptotal})

                }
                
                this.expenseTotal  = temp_perday   

               } catch (error) {
                   this.$q.notify({ //put dollor sign(q)
                        message: `Something went wrong! Try Again!`,
                        timeout: 3000, // in milliseconds; 0 means no timeout
                       color: 'red',
                       textColor: 'white', // if default 'white' doesn't fit
                       icon: 'error', //or  avatar: 'statics/boy-avatar.png',
                       position: 'top-right', // 'top', 'left', 'bottom-left' etc.
                   })
                   
                   console.log(error) 
                   
               }
            },

    },
    mounted (){
        this.data = this.get_supplierInformation_information
         var access = this.getters_instance_access_level
        var report = access.filter((el) => ( el.title == 'Reports'))
         
          console.log(report)
        setTimeout(() => {
          this.access_delete = report[0].accessLevel.delete
        }, 2000);
    },
}
</script>
<style lang="scss" >
.myitem{
    padding : 10px;
     text-align: center;
    margin:auto; 
}
.employeename{
    text-align: left;
}
.printSummary{
    display: none;
}
</style>