<template>
<div class="row">
    <div class="col-xs-12 col-sm-8 col-md-8 col-lg-8 " style="margin:auto; text-align:left">

          <q-card class="shadow-0" style="width : 900px; padding:20px ; text-align:left">
              <div class="row " >
                  
                  
                  <div class="col-xs-12 col-sm-12 col-md-12 col-lg-12 shadow-1" style="border-radius:  10px; padding:10px">
                      <div class="col-xs-12 col-sm-12 col-md-12 col-lg-12" style=" font-size : 20px">
                      <small>Add New Supplier</small>
                  </div>
                        <q-input dense v-model="model_company_name" type="text" label="Company Name" />
                            <q-input dense v-model="model_company_address" type="text" label="Address" />
                            <q-btn color="primary"  dense  label="Submit" style="margin-top: 5px; margin-bottom: 5px; text-align:left" @click="submit_new_supplier" />
                           

                  </div>
              </div>
            <div class="row  "   style="margin-top:10px" >
            
              
              <div class="col-xs-12 col-sm-12 col-md-12 col-lg-12 shadow-1" style="border-radius:  10px; padding : 10px" >
                    <div class="col-xs-12 col-sm-12 col-md-12 col-lg-12" style="text-align:center;padding:10px; font-size : 20px">
              Supplier Informtion
              </div>
              
               
                <q-expansion-item
                v-for ="(item,index) in getters_suppliers_information"
                :key="index"
                  
                  icon="perm_identity"
                  :label="item.companyName"
                 
                  group="somegroup"
                  color="primary"
                  
                >
            
                    <q-input v-model="item.companyName" dense  type="text" label="Supplier" />
                 <q-input v-model="item.address" dense  type="text" label="Address" />
                 <q-btn color="secondary" size="sm" dense style="margin-top: 10px; margin-bottom:10px" label="update" @click="update_info(item.companyName,item.address,item.id)" />
                     <q-btn color="red" size="sm" dense style="margin-top: 10px; margin-bottom:10px" label="delete" @click="delete_info(item.id)" />
              <table style="width: 100%;">
                  <tbody>
                      <tr>
                        <th style="width: 20%;">&nbsp; Action</th>
                          <th style="width: 40%;">&nbsp; Product Name</th>
                          <th style="width: 20%;">&nbsp; Unit</th>
                          <th style="width: 20%;">&nbsp; UnitCost/Price</th>  
                      </tr>
                      <tr :key="index" v-for="(info,index) in item.supplierProductList">
                        <td style="width: 20%;">&nbsp; 
                          <q-btn  flat color="grey" rounded size="sm" icon="delete" @click="event_delete_supplier_product(info.id)" dense  />
                          <q-btn  flat color="secondary" rounded size="sm"  @click="edit_supplier_product(info)" icon="edit" dense  />
                        </td>
                        <td style="width: 40%;">&nbsp; {{info.productName}}</td>
                        <td style="width: 20%;">&nbsp; {{info.unit }}</td>
                        <td style="width: 20%;">&nbsp; {{ info.unitCost}}</td>  
                    </tr>
                    
                  </tbody>
                  </table>
              <div class="row " style=" margin-bottom : 30px">
                 
                  
                  <div class="col-xs-12 col-sm-12 col-md-12 col-lg-12 shadow-1 animate__animated animate__fadeInLeft" style="padding : 20px; border-radius: 5px;">
                    <div>Add Item</div>
                    <q-input dense  v-model="item.productName" type="text" label="Product Name" />
                    <q-input dense  v-model="item.unit" type="text" label="Unit" />
                    <q-input dense  v-model="item.unitCost" type="number" min="1" max="999999999" label="Unit Cost / Price" />
                    <q-btn style="margin-top:10px"  outline color="secondary" size="sm" @click="event_save_products_supplier(item.productName,item.unit,item.unitCost,item.id)" label="Save"  />
                  </div>

                 
                  
              </div>
                </q-expansion-item>
              
              </div>
            </div>
          
          </q-card>


      


    </div>


    <q-dialog v-model="dlalog_edit_supplier_product" persistent>
          <q-card>
            <div class="row">
              <div class="col-xs-12 col-sm-12 col-md-12 col-lg-12" style="text-align:center;padding:10px; font-size : 20px">
                Supplies Report
              </div>
            </div>
            <q-card-section >
              
              <q-input v-model="object_edit_supplier.productName" type="text" label="Product Name" />
              <q-input v-model="object_edit_supplier.unit" type="text" label="Unit" />
              <q-input v-model="object_edit_supplier.unitCost" type="number" label="Unit Cost" />
            
            </q-card-section>
            <q-card-actions align="right">
              <q-btn flat label="Cancel" color="grey" v-close-popup />
              <q-btn  label="Update" @click="event_update_supplier_product(object_edit_supplier)" color="primary" outline  />
            </q-card-actions>
          </q-card>
        </q-dialog>

</div>
</template>
<style>
</style>
<script>

import { mapGetters } from 'vuex'
import axios from 'axios'
import { mapState } from 'vuex'
import { mapActions } from 'vuex';


export default {
    name : 'supplierComponent',
    data () {
        return {
            dlalog_edit_supplier_product : false,
             model_company_name : '',
              model_company_address : '',
              object_edit_supplier : {}
        }
    },
    computed :  {
        ...mapGetters([
            'getters_suppliers_information'
        ]),
        ...mapState(['global_hostname','config','global_image_id'])
    },
    methods : {
         
     ...mapActions([
  
      "action_get_supplies",
      "action_get_suppliesItems",
      "get_supplier_information",
      "get_supplier_products",
    ]),
    delete_info(id){
        
        this.$q.dialog({
            title: 'Confirm',
            message: 'Would you like to delete this information?',
            cancel: true,
            persistent: true
            }).onOk(() => {
                axios.delete(`${this.global_hostname}/api/SupplierInformation/${id}/`,this.config)
                .then(res => {
                    console.log(res)
                    this.$q.notify({ //put dollor sign(q)
                         message: `Successfully Delete!`,
                         timeout: 3000, // in milliseconds; 0 means no timeout
                        color: 'green',
                        textColor: 'white', // if default 'white' doesn't fit
                        icon: 'check', //or  avatar: 'statics/boy-avatar.png',
                        position: 'top-right', // 'top', 'left', 'bottom-left' etc.
                    })
                    this.get_supplier_information()
                    
                })
                .catch(err => {
                    console.log(err); 
                     this.$q.notify({ //put dollor sign(q)
                         message: `There is an error!`,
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
        
    },
    update_info(name,address,id){
        var payload = {
             "companyName": name,
            "address": address,
        }
        axios.put(`${this.global_hostname}/api/SupplierInformation/${id}/`,payload,this.config)
        .then( () => {
             this.$q.notify({ //put dollor sign(q)
           message: `New Product Supplier Successfully Updated! `,
           timeout: 3000, // in milliseconds; 0 means no timeout
          color: 'orange',
          textColor: 'white', // if default 'white' doesn't fit
          icon: 'check', //or  avatar: 'statics/boy-avatar.png',
          position: 'bottom', // 'top', 'left', 'bottom-left' etc.
        })

            this.get_supplier_information()
        })
        .catch(err => {
            console.log(err); 
        })

    },
         event_save_products_supplier(productName,unit,unitPrice,id){

             
      var payload = {
        "supplierInformation": `${this.global_hostname}/api/SupplierInformation/${id}/`,
        "unitCost":  unitPrice ,
        "unit":  unit,
        "productName": productName,
      }
      axios.post(`${this.global_hostname}/api/SupplierProducts/`,payload,this.config)
      .then(res => {
        console.log(res)
        this.$q.notify({ //put dollor sign(q)
           message: `New Product Supplier Successfully Save! `,
           timeout: 3000, // in milliseconds; 0 means no timeout
          color: 'orange',
          textColor: 'white', // if default 'white' doesn't fit
          icon: 'check', //or  avatar: 'statics/boy-avatar.png',
          position: 'bottom', // 'top', 'left', 'bottom-left' etc.
        })

     
        this.get_supplier_information()
     
      
      })
      .catch(err => {
        console.error(err); 
        this.$q.notify({ //put dollor sign(q)
           message: `Error! All Feilds must not be empty `,
           timeout: 3000, // in milliseconds; 0 means no timeout
          color: 'red',
          textColor: 'white', // if default 'white' doesn't fit
          icon: 'error', //or  avatar: 'statics/boy-avatar.png',
          position: 'bottom', // 'top', 'left', 'bottom-left' etc.
        })
      })
    },
         event_update_supplier_product(info){
      var payload = {
        "supplierInformation": info.supplierInformation,
        "unitCost":  info.unitPrice ,
        "unit":  info.unit,
        "productName": info.productName,
      }
      axios.put(`${this.global_hostname}/api/SupplierProducts/${info.id}/`,payload,this.config)
      .then(res => {
        console.log(res)
        this.$q.notify({ //put dollor sign(q)
               message: `Successfully Updated!`,
               timeout: 3000, // in milliseconds; 0 means no timeout
              color: 'primary',
              textColor: 'white', // if default 'white' doesn't fit
              icon: 'check', //or  avatar: 'statics/boy-avatar.png',
              position: 'bottom', // 'top', 'left', 'bottom-left' etc.
            })
         
        this.get_supplier_information()


      })
      .catch(err => {
        console.error(err); 
        
        this.$q.notify({ //put dollor sign(q)
           message: `Error! `,
           timeout: 3000, // in milliseconds; 0 means no timeout
          color: 'red',
          textColor: 'white', // if default 'white' doesn't fit
          icon: 'error', //or  avatar: 'statics/boy-avatar.png',
          position: 'bottom', // 'top', 'left', 'bottom-left' etc.
        })
      })
    },
        submit_new_supplier(){
                    if (this.model_company_name.length <= 0) {
                        alert('Company Name must be filled!')

                        /* eslint-disable */  return 
                        
                    }
                    var payload ={
                        "companyName": this.model_company_name,
                        "address": this.model_company_address
                    }
                    axios.post(`${this.global_hostname}/api/SupplierInformation/`,payload,this.config)
                    .then(res => {
                        console.log(res)
                    
                        this.$q.notify({ //put dollor sign(q)
                        message: `Successfully Save!`,
                        timeout: 3000, // in milliseconds; 0 means no timeout
                        color: 'orange',
                        textColor: 'white', // if default 'white' doesn't fit
                        icon: 'check', //or  avatar: 'statics/boy-avatar.png',
                        position: 'bottom', // 'top', 'left', 'bottom-left' etc.
                        })
                    
                        this.get_supplier_information()
                   

                    })
                    .catch(err => {
                        console.error(err); 
                    })

        },
         edit_supplier_product(item){
      this.object_edit_supplier = item
      this.dlalog_edit_supplier_product = true
    },
        event_delete_supplier_product(id){
    
                            this.$q.dialog({
                                title: 'Confirm',
                                message: 'Would you like delete this information?',
                                cancel: true,
                                persistent: true
                                }).onOk(() => {
                                // alert('You cant delete information by this time')
                        
                                // /* eslint-disable */  return 
                            
                                axios.delete(`${this.global_hostname}/api/SupplierProducts/${id}/`,this.config)
                                .then(res => {
                                    console.log(res)
                                    this.$q.notify({ //put dollor sign(q)
                                    message: `Successfully Delete!`,
                                    timeout: 3000, // in milliseconds; 0 means no timeout
                                    color: 'primary',
                                    textColor: 'white', // if default 'white' doesn't fit
                                    icon: 'check', //or  avatar: 'statics/boy-avatar.png',
                                    position: 'bottom', // 'top', 'left', 'bottom-left' etc.
                                    })

                              
                            
                                this.get_supplier_information()
                           


                                })
                                .catch(err => {
                                    
                                    console.error(err); 
                                this.$q.notify({ //put dollor sign(q)
                                message: `Error! All Feilds must not be empty`,
                                timeout: 3000, // in milliseconds; 0 means no timeout
                                color: 'red',
                                textColor: 'white', // if default 'white' doesn't fit
                                icon: 'error', //or  avatar: 'statics/boy-avatar.png',
                                position: 'bottom', // 'top', 'left', 'bottom-left' etc.
                                })


                                })
                                }).onOk(() => {
                                }).onCancel(() => {
                                }).onDismiss(() => {
                            })
      

     },  

    }
}
</script>
