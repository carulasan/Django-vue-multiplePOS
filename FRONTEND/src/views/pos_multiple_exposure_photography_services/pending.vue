<template>
     <div>
     <div class="row">
       <div class="col-xs-12 col-sm-12 col-md-8 col-lg-8" style="margin:auto; ">
                <q-breadcrumbs>
                    <q-breadcrumbs-el  label="Pending" icon="pending_actions" />
                    <q-breadcrumbs-el label="" />
                    
                </q-breadcrumbs>
        </div>
  </div>
         <div class="row" v-if="pending_add_not == true">
             <div class="col-xs-12 col-sm-12 col-md-8 col-lg-12">
                 <contentComponent />
             </div>
         </div>
       
        <div class="row" style="margin-bottom : 20px;margin-top : 50px">
            
             <div class="col-xs-12 col-sm-12 col-md-8 col-lg-12 animate__animated animate__fadeInLeft" >
                 <q-btn color="secondary" icon="add" @click="pending_add_not = true" v-if="pending_add_not == false" outline label="New Pending"  />
                  <q-btn color="primary" icon="close" @click="pending_add_not = false" v-if="pending_add_not == true"  outline label="close"  />
             </div>
        </div>
        <div class="row">
            
            <div class="col-xs-12 col-sm-12 col-md-10 col-lg-10 animate__animated animate__fadeIn " style="margin:auto">
                
                  <q-table title="Pending List" :rows-per-page-options="[0]" style="border-radius: 10px" :filter="filter"  class="animate__animated animate__fadeIn shadow-1"    :data="getters_pending" :columns="pending_column" row-key="id">
             <template v-slot:top-right>
                 <q-input borderless dense debounce="300" v-model="filter" placeholder="Search">
                       <template v-slot:append>
                             <q-icon name="search" />
                      </template>
                  </q-input>
              </template>
             <template v-slot:body="props">
                 <q-tr key="id" :props="props" style="cursor :pointer ;">
                   
                      <q-td auto-width>
                        <span>
                                <q-tooltip >
                                    Expand Row
                                </q-tooltip>
                             <q-btn size="sm" color="primary" round dense @click="props.expand = !props.expand" :icon="props.expand ? 'visibility_off' : 'visibility'" />
                        </span>
                        <span>
                               <q-tooltip>
                                  Edit Information
                               </q-tooltip>
                                <q-btn color="secondary" size="sm" @click="event_edit_information(props.row)" style="margin-left:10px" dense  icon="edit"  />
                           </span>
                         <span>
                                <q-tooltip >
                                    Print Reciept
                                </q-tooltip>
                             <q-btn size="sm" color="secondary" round dense @click="re_print_receipt(props.row)" icon="print" style="margin-left:10px" />
                        </span>
                            <span>
                               <q-tooltip>
                                  Set Status to Cancel Order
                               </q-tooltip>
                                 <q-btn color="red" size="sm" @click="event_cancel_order(props.row.id,props.row.customer)" style="margin-left:10px" dense icon="delete"  rounded  />
                            </span>
                           <!-- <span>
                               <q-tooltip>
                                  Set Status to Claimed
                               </q-tooltip>
                                <q-btn color="green" size="sm" @click="event_set_to_claimed(props.row)" style="margin-left:10px" dense  icon="check"  />
                           </span> -->
                           
                    </q-td>
                     <q-td key="customer" :props="props">
                             {{ props.row.customer }}
                     </q-td> 
                     <q-td key="address" :props="props">
                             {{ props.row.address }}
                     </q-td> 
                     <q-td key="contactNumber" :props="props">
                             {{ props.row.contactNumber }}
                     </q-td> 
                      <q-td key="totalAmountOrder" :props="props">
                            <q-badge color="secondary" text-color="white" :label="props.row.totalAmountOrder" />
                     </q-td> 
                      <q-td key="deposit" :props="props">
                           
                               <q-badge color="primary" text-color="white" :label="props.row.deposit" />
                     </q-td> 
                      <q-td key="balance" :props="props">
                            <q-badge color="green" v-if="props.row.balance == 0" text-color="white" label="paid" />
                            <q-badge v-else color="red" text-color="white" :label="props.row.balance" />
                     </q-td>
                       <q-td key="date_due" :props="props">
                             {{ props.row.date_due }}
                     </q-td>
                       <q-td key="preparedBy" :props="props">
                             {{ props.row.preparedBy }}
                     </q-td>
                        <q-td key="date_created" :props="props">
                             {{ props.row.date_created }}
                     </q-td>
                 </q-tr>
                 <q-tr v-show="props.expand" :props="props">
                    <q-td colspan="100%">
                        <div class="row">
                            <div class="col-xs-12 col-sm-8 col-md-8 col-lg-8 shadow-1"  style="margin:auto ;border-radius:  10px;">
                                <div class="col-xs-12 col-sm-12 col-md-12 col-lg-12" style="text-align:left;padding:10px; font-size : 20px">
                                Deposit
                                </div>
                                
                                   
                                   <table >
                                        <thead>
                                            <tr>
                                                <td>Amount</td>
                                                <td>Date Created</td>
                                               
                                                   
                                            </tr>
                                        </thead>
                                        <tbody>
                                            <tr v-for="(item,index) in props.row.customerDepositList" :key="index">
                                            
                                                 <td> <q-badge color="primary" text-color="white" :label="item.deposit" /> </td>
                                                  <td> {{ new Date(item.date_created).toString().substr(0,15) }} </td>
                                             
                                            </tr>
                                        </tbody>

                                   </table>
                                        
                                   
                            </div>
                            <div class="col-xs-12 col-sm-8 col-md-8 col-lg-8 shadow-1"  style="margin:auto ;border-radius:  10px;">
                                 <div class="col-xs-12 col-sm-12 col-md-12 col-lg-12" style="text-align:left;padding:10px; font-size : 20px">
                                Order List
                                </div>
                                   
                                   <table >
                                        <thead>
                                            <tr>
                                                <td>Action</td>
                                                <td>Product Name | Item</td>
                                                 <td>Price</td>
                                                  <td>Quantity</td>
                                                   <td>Total Price</td>
                                                   
                                            </tr>
                                        </thead>
                                        <tbody>
                                            <tr v-for="(item,index) in props.row.customerListOrder" :key="index">
                                                <td>
                                                    <q-tooltip>
                                                        Remove Item
                                                    </q-tooltip>
                                                    <q-btn color="secondary" size="sm" dense rounded icon="close"  />
                                                </td>
                                                 <td> <q-badge color="primary" text-color="white" :label="item.product" /> </td>
                                                  <td> {{item.price}} </td>
                                                   <td> {{item.quantity}} </td>
                                                    <td>  <q-badge color="secondary" text-color="white" :label="item.totalAmmount" /></td>
                                            </tr>
                                        </tbody>

                                   </table>
                                        
                                   
                            </div>
                            



                        </div>
                      
                    </q-td>
                    

                 </q-tr>
              </template>
         </q-table>
        
            </div>
        </div>

        <q-dialog v-model="dialog_pending" >
                 <q-card style="padding : 20px ; width : 500px">
                     <div class="col-xs-12 col-sm-12 col-md-12 col-lg-12" style="text-align:center;padding:10px; font-size : 20px">
                        Update Transaction
                     </div>
                   
                     <q-card-section >
                        <q-input v-model="model_customer" style="margin-bottom : 5px" type="text" label="Enter Customer Name" />
                        <q-input v-model="model_address" style="margin-bottom : 5px" type="text" label="Address" />
                        <q-input hint="09XXXXXXXXX (11-digits)" mask="###########" v-model="model_contactnumber"  min="1" max="11" style="margin-bottom : 5px" type="text" label="Contact Number" />
                        <q-input readonly v-model="model_total" style="margin-bottom : 5px" type="number"  label="Total" />
                        <div class="row" style="padding : 10px ;margin:auto; " >
                          <!-- <div class="col-xs-12 col-sm-12 col-md-12 col-lg-12" style="margin:auto;">
                            <q-radio @input="event_choose_deposit" v-model="deposit_or_fullypaid" val="deposit" label="Deposit" />
                            <q-radio   @input="event_choose_paid"   v-model="deposit_or_fullypaid" val="fullpaid" label="Full Paid" />
                          
                           
                            
                          </div> -->
                          <div class="col-xs-12 col-sm-12 col-md-12 col-lg-12" v-if="deposit_or_fullypaid == 'deposit'">
                                <div class="col-xs-12 col-sm-12 col-md-12 col-lg-12" style="text-align:left; font-size : 20px">
                                    <small>Previous Deposit</small>
                                    <div>
                                      <span v-if="computed_balance > 0">
                                      <small>Status :</small> <q-badge color="secondary"  label="With Balance" />
                                    
                                    </span>
                                    <span v-if="computed_balance  == 0 && !isNaN(computed_balance)">
                                     <small> Status : </small><q-badge color="primary"  label="Paid" />
                                    
                                    </span>

                                    <span v-if="computed_balance < 0">
                                      <small>Status :</small> <q-badge color="red"  label="Opps invalid input check total pay is less than deposit." />
                                    </span>
                                    
                                 </div>
                                </div>
                                
                                      <q-input dense v-model="item.deposit" hint="" :key="index" v-for="(item,index) in object_deposit"  readonly type="number" mask="********" min="1" max="9999" :label="new Date(item.date_created).toString().substr(0,15)" />
                                 
                                  <span  v-if="check_balance == true" >
                                        <q-input dense v-model="mode_new_deposit" hint="Check the customer balance for reference"  type="number" mask="********" min="1" max="9999" label="Please enter new deposit" />
                                         <q-btn color="secondary"   @click="add_deposit(object_deposit,mode_new_deposit,computed_balance)" dense icon="check" label="save"   />
                                  </span>
                                 
                          </div>
                        
                        </div>
                        
                            
                                <q-input  readonly v-model="computed_balance" style="margin-bottom : 5px" type="number"  label="Customer Balance">
                                <template v-slot:append>
                                        <q-circular-progress
                                        style="margin-left:10px"
                                        indeterminate
                                        v-if="circular_loading == true"
                                    
                                    />
                                </template>
                        </q-input>

                        
                            
                        
                        <q-input  label="Due Date" v-model="model_due_date" mask="date" :rules="['date']">
                            <template v-slot:append>
                            <q-icon name="event" class="cursor-pointer">
                            <q-popup-proxy ref="qDateProxy" transition-show="scale" transition-hide="scale">
                              <q-date v-model="model_due_date">
                              <div class="row items-center justify-end">
                                <q-btn v-close-popup label="Close" color="primary" flat />
                              </div>
                              </q-date>
                              </q-popup-proxy>
                              </q-icon>
                            </template>
                        </q-input>
                      
                     </q-card-section>
                     <!-- <q-card-actions align="right">
                         <q-btn flat label="Cancel" color="grey" v-close-popup />
                      
                         <q-btn  @click="update_information_customer_order(update_id)" label="Submit" color="primary"  />
                     </q-card-actions> -->
                 </q-card>
             </q-dialog>

           <printable id="re_printPending" />

        
     </div>

</template>
<script>


import contentComponent from '../../components/pos_mutlple_exposure_photgraphy_services/pending/contentComponent.vue'
import printable from "../../components/pos_mutlple_exposure_photgraphy_services/printable_design/reprintPending.vue";
import { mapGetters } from 'vuex';
import axios from "axios";

import { mapState } from 'vuex';
import { mapMutations } from 'vuex';
import { mapActions } from 'vuex';



export default {
    name: "pending",
    components:{
        contentComponent,
        printable ,
        
    },
    computed: {
        ...mapGetters([
            'getters_pending',
        ]),
          ...mapState([
            'global_hostname',
            'instance'
        ]),
         computed_balance (){
            var total = 0
            var temp_deposit = this.object_deposit
            for (let index = 0; index < temp_deposit.length; index++) {
                const element = temp_deposit[index];
                total = total + parseFloat(element.deposit)              
            }
            total = total + parseFloat(this.mode_new_deposit)
            var final = this.model_total - total
            return final
         }
    },
    data() {
        return {
                circular_loading : false,
                check_balance : true,
              deposit_or_fullypaid : 'deposit',
              update_id : 0,
                dialog_pending : false,
                payload_to_update : {},
                model_due_date : '',
                model_customer : '',
                model_address : '',
                model_contactnumber : '',
                temp_deposit : 0,
                mode_new_deposit : 0,
                model_deposit : '',
                model_total : '',
           pending_add_not : false,
           selected : [],
    filter : '',
    pending_column: [
        { name: "id", label: "Actions | Updated Status", field: "id" ,sortable: true,  align: "right"},
        { name: "customer", label: "Customer", field: "customer" ,sortable: true,  },
      
        { name: "address", label: "Address", field: "address" ,sortable: true,  },
         { name: "contactNumber", label: "ContactNumber", field: "contactNumber" ,sortable: true,  },
          { name: "totalAmountOrder", label: "Total Ammount", field: "totalAmountOrder" ,sortable: true, align: "right" },
            { name: "deposit", label: "Deposit", field: "deposit" ,sortable: true, align: "right" },
             { name: "balance", label: "Balance", field: "balance" ,sortable: true, align: "right" },     
           { name: "date_due", label: "Due Date", field: "date_due" ,sortable: true, align: "right" },       
          { name: "preparedBy", label: "Prepared By", field: "preparedBy" ,sortable: true,  },
           { name: "date_created", label: "Date Created", field: "date_created" ,sortable: true,  },
        
        ],
    pengindata : [
        {
        "url": "http://192.168.100.106:4000/api/customer/36/",
        "id": 36,
        "customer": null,
        "date_due": null,
        "pending" : false,
        "balance": "0.00",
        "deposit": "0.00",
        "address": null,
        "contactNumber": null,
        "images": null,
        "preparedBy": "Brylle",
        "totalAmountOrder": "100.00",
        "date_created": "2020-08-30T02:39:44.366126Z",
        "date_updated": "2020-08-30T02:39:44.366126Z"
    },
     {
        "url": "http://192.168.100.106:4000/api/customer/36/",
        "id": 3,
        "customer": null,
        "date_due": null,
        "pending" : false,
        "balance": "0.00",
        "deposit": "0.00",
        "address": null,
        "contactNumber": null,
        "images": null,
        "preparedBy": "Brylle",
        "totalAmountOrder": "100.00",
        "date_created": "2020-08-30T02:39:44.366126Z",
        "date_updated": "2020-08-30T02:39:44.366126Z"
    },
    ],
    object_deposit : [],
    

        }
    },
    methods : {
          ...mapMutations([
      "mutate_subtotal", //also supports payload `this.nameOfMutation(amount)`
      "mutate_empty_customer_order",
      'mutate_reciept_information',
      'mutate_clear_order',
      'mutate_reciept_pending'
    ]),
     ...mapActions([
      "action_getCategory", //also supports payload `this.nameOfAction(amount)`
      "action_getProduct",
      "action_view_products",
      "action_getImages",
      "action_get_orders",
      "action_get_expenses",
      "action_get_expenses_items",
       'action_get_supplies',
      'action_get_suppliesItems',
      'action_get_customer',
      'actions_save_user_log'

    ]),
    async add_deposit(object_deposit,deposit){
          var res = 0
        for (let index = 0; index < object_deposit.length; index++) {
            const element = object_deposit[index];
            res = res + parseFloat(element.deposit)
            
        }
        res = res + parseFloat(deposit) //total deposit
        var newbalance =  parseFloat(this.model_total) - res 


        if (res > parseFloat(this.model_total)) {
            alert('Customer balance is less than deposit. please customer balance as your reference.')
            return
        }
      

          var payload = {
                "pending": true,
                  "customer": this.model_customer,
                  "date_due": this.model_due_date,
                  "balance": newbalance,
                  "address": this.model_address,
                  "contactNumber":this.model_contactnumber,
                  "images": null,
                  "preparedBy": this.instance[0].first_name,
                  "totalAmountOrder": this.model_total,
        }
       
       /* eslint-disable */ 
      
       
        //update balance
        await axios.put(`${this.global_hostname}/api/customer/${this.update_id}/`,payload)
                .then(res => {
                    console.log(res)
                     this.$q.notify({ //put dollor sign(q)
                                     message: `Pending Information Successfully Updated!`,
                                     timeout: 3000, // in milliseconds; 0 means no timeout
                                    color: 'primary',
                                    textColor: 'white', // if default 'white' doesn't fit
                                    icon: 'check', //or  avatar: 'statics/boy-avatar.png',
                                    position: 'top', // 'top', 'left', 'bottom-left' etc.
                                })
                                this.dialog_pending = false

             axios.post(`${this.global_hostname}/api/customerDeposit/`, {
              "customerOrder": `${this.global_hostname}/api/customer/${this.update_id}/`,
                "deposit": deposit,
              })
                 .then(function () {

                })
            .catch(function () {
                })


                                
                this.action_get_customer()
                    this.action_getCategory();
                    this.action_getProduct();
                    this.action_getImages();
                
                    this.action_get_expenses()
                    this.action_get_expenses_items()
                    this.action_get_supplies()
                    this.action_get_suppliesItems()
                    this.mutate_clear_order()
                    this.mode_new_deposit = 0

                })
                .catch(err => {
                    console.error(err); 
                })



     
       
        
          
         var create_logs = {
                 "userInstance": `${this.global_hostname}/api/user/${this.instance[0].id}/`,
              "description": `Pending : ${this.instance[0].first_name} update customer order information pending.`,
               }
              this.actions_save_user_log(create_logs)

            
        

    },
    re_print_receipt(item){
          var payload = item
            var customerOrder  =item.customerListOrder

            
            this.mutate_reciept_pending({'reciept_id' :item.id,'global_preparedby' : this.instance[0].first_name, 'customerOrder' :  customerOrder ,'payload_info' : payload})

           
      function popup() {
         var divToPrint = document.getElementById('re_printPending');
        var popupWin = window.open('', '_blank', 'width=400,height=600');
        popupWin.document.open();
        popupWin.document.write("<html><head><link rel='stylesheet'  href='https://cdnjs.cloudflare.com/ajax/libs/animate.css/4.0.0/animate.min.css' /> <style> @page{margin :0;} table{  font-family: 'Montserrat', sans-serif; }</style> </head><body onload='window.print()'>" + divToPrint.innerHTML + '</html>');
        popupWin.document.close();
  

    }

           setTimeout(() => {
                
                

    popup()

            }, 1000);
    },
    event_choose_paid() {
        this.circular_loading = true
         setTimeout(() => {
           this.model_deposit = this.model_total 
           this.circular_loading = false
          
     }, 1000);

       
      
    },
     event_choose_deposit() {
    this.circular_loading = true
        setTimeout(() => {
            this.model_deposit =  this.temp_deposit
            this.circular_loading = false
        }, 1000);

    },
     update_information_customer_order(update_id){


        
    
                  var payload = {
                            "pending": true,
                  "customer": this.model_customer,
                  "date_due": this.model_due_date,
                  "balance": this.computed_balance,
                  "address": this.model_address,
                  "contactNumber":this.model_contactnumber,
                  "images": null,
                  "preparedBy": this.instance[0].first_name,
                  "totalAmountOrder": this.model_total,


              }

            var create_logs = {
                 "userInstance": `${this.global_hostname}/api/user/${this.instance[0].id}/`,
              "description": `Pending : ${this.instance[0].first_name} update customer order information pending.`,
               }
              this.actions_save_user_log(create_logs)

               
                axios.put(`${this.global_hostname}/api/customer/${update_id}/`,payload)
                .then(res => {
                    console.log(res)
                     this.$q.notify({ //put dollor sign(q)
                                     message: `Pending Information Successfully Updated!`,
                                     timeout: 3000, // in milliseconds; 0 means no timeout
                                    color: 'primary',
                                    textColor: 'white', // if default 'white' doesn't fit
                                    icon: 'check', //or  avatar: 'statics/boy-avatar.png',
                                    position: 'top', // 'top', 'left', 'bottom-left' etc.
                                })
                                this.dialog_pending = false
                                
                this.action_get_customer()
                    this.action_getCategory();
                    this.action_getProduct();
                    this.action_getImages();
                
                    this.action_get_expenses()
                    this.action_get_expenses_items()
                    this.action_get_supplies()
                    this.action_get_suppliesItems()
                    this.mutate_clear_order()

                })
                .catch(err => {
                    console.error(err); 
                })
           
        
        

    },
           
    event_edit_information(item){

               
                this.payload_to_update = item
                this.model_due_date = item.date_due
                this.model_customer =item.customer
                this.model_address = item.address
                this.model_contactnumber = item.contactNumber
                this.object_deposit = item.customerDepositList
        
                this.model_total = item.totalAmountOrder
                this.update_id = item.id
                 this.dialog_pending = true
                 var total = 0
                    var temp_deposit = this.object_deposit
                    for (let index = 0; index < temp_deposit.length; index++) {
                        const element = temp_deposit[index];
                        total = total + parseFloat(element.deposit)              
                    }
                    total = total + parseFloat(this.mode_new_deposit)
                    var final = this.model_total - total
             

                setTimeout(() => {
                     if (this.final == 0) {
                     this.check_balance = false
                    } 
                    if (this.final >  0) {
                     this.check_balance = true
                    }
                }, 1000);



    },
    event_set_to_claimed(item){
    
        this.$q.dialog({
            title: 'Confirm - Customer order will set to claimed. Click OK Button to removed the pending list',
            message: 'Would you like to continue?',
            cancel: true,
            persistent: true
            }).onOk(() => {
                var payload = item
                payload.pending = false
                    var create_logs = {
                 "userInstance": `${this.global_hostname}/api/user/${this.instance[0].id}/`,
              "description": `Pending : ${this.instance[0].first_name} update the pending information to set as claimed for customer name : ${payload.customer}. `,
               }
              this.actions_save_user_log(create_logs)



                axios.put(`${this.global_hostname}/api/customer/${payload.id}/`,payload)
                .then(res => {
                    console.log(res)
                     this.$q.notify({ //put dollor sign(q)
                                     message: `Set to claimed Successfull!`,
                                     timeout: 3000, // in milliseconds; 0 means no timeout
                                    color: 'primary',
                                    textColor: 'white', // if default 'white' doesn't fit
                                    icon: 'check', //or  avatar: 'statics/boy-avatar.png',
                                    position: 'top', // 'top', 'left', 'bottom-left' etc.
                                })
                                
                this.action_get_customer()
                    this.action_getCategory();
                    this.action_getProduct();
                    this.action_getImages();
                
                    this.action_get_expenses()
                    this.action_get_expenses_items()
                    this.action_get_supplies()
                    this.action_get_suppliesItems()
                    this.mutate_clear_order()

                })
                .catch(err => {
                    console.error(err); 
                })
            }).onOk(() => {
             }).onCancel(() => {
             }).onDismiss(() => {
        })
        

    },
            event_cancel_order(id,customer){
                    
                  
                    this.$q.dialog({
                        title: 'Confirm-Customer Cancel the Order. Click ok button to removed the pending list',
                        message: 'Are you sure would you like to remove this file?',
                        cancel: true,
                        persistent: true
                        }).onOk(() => {

                                 var create_logs = {
                                        "userInstance": `${this.global_hostname}/api/user/${this.instance[0].id}/`,
                                    "description": `Pending : ${this.instance[0].first_name} delete the pending information for customer name : ${customer}. `,
                                    }
                                this.actions_save_user_log(create_logs)


                            axios.delete(`${this.global_hostname}/api/customer/${id}/`,)
                            .then(res => {
                                console.log(res)
                                this.$q.notify({ //put dollor sign(q)
                                     message: `Successfully Delete!`,
                                     timeout: 3000, // in milliseconds; 0 means no timeout
                                    color: 'primary',
                                    textColor: 'white', // if default 'white' doesn't fit
                                    icon: 'check', //or  avatar: 'statics/boy-avatar.png',
                                    position: 'top', // 'top', 'left', 'bottom-left' etc.
                                })
                                
                                    this.action_get_customer()
    this.action_getCategory();
    this.action_getProduct();
    this.action_getImages();
    this.action_get_expenses()
     this.action_get_expenses_items()
      this.action_get_supplies()
      this.action_get_suppliesItems()
    this.mutate_clear_order()
                            })
                            .catch(err => {
                                console.error(err); 
                                this.$q.notify({ //put dollor sign(q)
                                     message: `error!`,
                                     timeout: 3000, // in milliseconds; 0 means no timeout
                                    color: 'red',
                                    textColor: 'white', // if default 'white' doesn't fit
                                    icon: 'error', //or  avatar: 'statics/boy-avatar.png',
                                    position: 'top-right', // 'top', 'left', 'bottom-left' etc.
                                })
                            })

                        }).onOk(() => {
                         }).onCancel(() => {
                         }).onDismiss(() => {
                    })
                    
            }
    }
    
}
</script>
<style lang="scss" >

</style>