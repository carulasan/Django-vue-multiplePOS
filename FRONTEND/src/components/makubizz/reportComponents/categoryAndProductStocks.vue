<template>
   
   <div class="row">
       <div class="col-xs-12 col-sm-12 col-md-12 col-lg-12" style="margin:auto;">
           
           <div class="col-xs-12 col-sm-12 col-md-12 col-lg-12" style="text-align:center;padding:10px; font-size : 20px">
                Stocks Monitoring
           </div>
   
 
            <q-expansion-item
              expand-separator
              group="somegroup"
              class="shadow-1"
              :label="item.title"
              style="font-weight : 800 ; text-align:left; border-radius:  10px; width : 100%;" 
              v-for="(item,index) in categoryAndProduct"
              :key="index"
            >
            

                 <table class="shadow-0" style="width: 100%; border-radius:  10px;" >
                  <tbody>
                      <tr>
                          <th >&nbsp; Stocks </th>
                          <th >&nbsp;Product </th>
                           <th >&nbsp;Unit </th>
                          <th >&nbsp;Supplier </th>
                          <th >&nbsp; Supplier Price</th>
                          <th >&nbsp; Surcharge</th>
                        <th >&nbsp; Selling Price</th>
                        
                           
                      </tr>
                      <tr :key="index" v-for="(info,index) in item.products">
                           <td @click="update_stocks(info)"  style="border-radius:  10px; cursor : pointer">&nbsp; 
                                <q-badge :color="parseInt(info.stocks) < 11 ? 'red' : 'primary'" class="shadow-5" > {{ info.stocks}}  </q-badge> <q-btn color="secondary" flat label="Click to update" size="sm" dense rounded  />

                            </td>  

                        <td >&nbsp; {{info.productName}}</td>
                        <td >&nbsp; {{info.unit}}</td>
                         <td >&nbsp; {{info.supplierName}}</td>
                        <td >&nbsp;  &#8369; {{info.supplierPrice }}</td>
                        <td>&nbsp;  &#8369; {{ info.surcharge}}</td>  
                        <td >&nbsp; &#8369; {{ ( parseFloat(info.supplierPrice) + parseFloat(info.surcharge)) }}</td>
                       
                    </tr>


                    
                  </tbody>
                  </table>
                   

            </q-expansion-item>
       </div>

         <q-dialog v-model="dialog_category">
      <q-card style="width : 400px">
       <div class="row" style="padding : 10px;">
                <div class="col-xs-12 col-sm-12 col-md-12 col-lg-12" style="padding:10px; font-size : 20px">
                    New Category
                     <q-input style="width : 100%" v-model="model_category" type="text" dense label="Please Enter Category Name" />
                </div>
                
            
            </div>
        <q-card-actions align="right">
          <q-btn flat label="Cancel" color="grey" v-close-popup />
          <q-btn flat label="Submit" color="secondary" @click="save_supplier" />
        </q-card-actions>
      </q-card>
    </q-dialog>

    <q-dialog v-model="dialog_supplier" >
        <q-card >
            <div class="row">
                <div class="col-xs-12 col-sm-12 col-md-12 col-lg-12">
                    <q-bar dark class="bg-primary text-white">
                        <q-btn dense  round icon="close" size="8.5px"  v-close-popup color="red" />
                      
                        <div class="col text-center text-weight-bold">
                           Supplier Information
                        </div>
                    </q-bar>
                    <q-table   style="border-radius:  10px; "   :filter="filter" class="animate__animated animate__fadeIn shadow-0"     :data="getters_suppliers_information" :columns="allrecord_column" row-key="id">
                        <template v-slot:top-right>
                            <q-input borderless dense debounce="300" v-model="filter" placeholder="Search">
                                  <template v-slot:append>
                                        <q-icon name="search" />
                                 </template>
                             </q-input>
                         </template>
                        <template v-slot:body="props">
                            <q-tr :props="props" style="cursor :pointer ;">
                               

                                   
                                    <q-td auto-width>
                                        <q-btn size="sm" color="primary" round dense @click="props.expand = !props.expand" :icon="props.expand ? 'visibility_off' : 'visibility'" />
                                    </q-td>
                                    <q-td key="companyName" :props="props">
                                            {{ props.row.companyName }}
                                    </q-td> 
                                     <q-td key="address" :props="props">
                                            {{ props.row.address }}
                                    </q-td> 
                            </q-tr>
                                <q-tr v-show="props.expand" :props="props">
                                        <q-td colspan="100%">
                                                      
                                                      <table class="table">
                                                          <thead>
                                                              <tr>
                                                                  <th>Action</th>
                                                                  <th>Product Name</th>
                                                                  <th>Unit</th>
                                                                  <th>Supplier Price</th>
                                                              </tr>
                                                          </thead>
                                                          <tbody>
                                                              <tr :key="index" v-for="(item,index) in props.row.supplierProductList">
                                                                  <td>
                                                                      <q-btn v-close-popup @click="event_choose_supplier(props.row.companyName,item.productName,item.unit, item.unitCost)" color="secondary" size="sm" dense rounded icon="add"  />
                                                                  </td>
                                                                  <td>{{ item.productName }}</td>
                                                                  <td>{{ item.unit }}</td>
                                                                  <td>{{ item.unitCost }}</td>
                                                              </tr>
                                                              
                                                          </tbody>
                                                      </table>
                                        </q-td>
                                </q-tr>
                                            
                         </template>
                    </q-table>
                    
                    
                </div>
            </div>
           
        </q-card>
    </q-dialog>

    <q-dialog v-model="dialog_edit_product" persistent>
        <q-card>
            <q-bar dark class="bg-primary text-white">
                <q-btn dense  round icon="close" v-close-popup size="8.5px" color="red" />
               
                <div class="col text-center text-weight-bold">
                   Edit Product
                </div>
            </q-bar>
            <div class="row" style="padding : 10px">
                <div class="col-xs-12 col-sm-12 col-md-12 col-lg-12">
                     
                        <q-input v-model="product_object_edit.productName" dense type="text" label="productName" />
                         <q-input v-model="product_object_edit.unit" dense type="text" label="Unit" />
                         <q-input v-model="product_object_edit.supplierName" dense type="text" label="supplierName" />
                          <q-input v-model="product_object_edit.supplierPrice" dense mask="####################" type="text" label="supplierPrice" />
                           <q-input v-model="product_object_edit.surcharge" mask="####################" dense type="text" label="surcharge" />
                            
                       <div style="margin: auto; text-align:center" >
                           <div class="col-xs-12 col-sm-12 col-md-12 col-lg-12" style="text-align:center;padding:10px; font-size : 20px">
                               Image
                            </div>
                           
                            <img style="max-height : 200px ;max-width : 300px ; margin: auto"  :src="product_object_edit.actual_image">
                       </div>
                       <div class="col-xs-12 col-sm-12 col-md-12 col-lg-12" style="text-align:left;padding:10px; font-size : 20px">
                           <small>CHANGE IMAGE</small>
                       </div>
                       
                       <uploader />
                </div>
                <q-btn color="primary"  label="update" @click="update_product(product_object_edit)" />
            </div>
           
        </q-card>
    </q-dialog>

    <q-dialog v-model="dialog_update_stocks" persistent>
        <q-card>
            <q-bar dark class="bg-primary text-white">
                <q-btn dense  round icon="close" v-close-popup size="8.5px" color="red" />
               
                <div class="col text-center text-weight-bold">
                   Update Stocks : <q-badge color="secondary" :label="update_stocks_item.productName" />
                </div>
            </q-bar>
            <div class="row" style="padding : 10px">
                <div class="col-xs-12 col-sm-12 col-md-12 col-lg-12">
                     
                    <q-input v-model="update_stocks_item.stocks" dense type="text" label="Current Stocks" hint="Please update stocks - (Real number required)" />
                     
                </div>
                <q-btn color="primary"  label="update" @click="update_stocker_function(update_stocks_item)" />
            </div>
           
        </q-card>
    </q-dialog>

   
    



   </div>
    

     
</template>
<script>


import { mapGetters, mapState } from 'vuex'
import axios from 'axios'


import { mapActions,mapMutations } from 'vuex'


export default {
    name: "categoryComponent",

    data(){
        return { 
            btnupdate : false,
            dialog_edit_product : false,
            product_object_edit : {},
            model_uname : '',
            model_sup : '',
                                        model_pname : '',
                                        model_psname : '',
                                        model_sname : '',
                                        model_stocks : '',
                                        image_id : 0,
model_supplier_name : '',
model_supplier_address : '',

            dialog_category : false,
            dialog_supplier : false,
            model_category : '',
            supplier_id : 0,
            filter : '',
            allrecord_column: [
                { name: "id", label: "Action", field: "id" ,sortable: true,  align: "right"},
                { name: "companyName", label: "Supplier Name", field: "companyName" ,sortable: true,  align: "right"},
                { name: "address", label: "Supplier Address", field: "address" ,sortable: true,  align: "right"},
                ],
                update_stocks_item : {},
                dialog_update_stocks :false
           
        }

    },
    computed : {
        ...mapGetters(
            ['categoryAndProduct','getters_suppliers_information']
        ),
        ...mapState(['global_hostname','config','global_image_id'])
    },
    methods : {
        ...mapActions(['action_getProduct','action_getImages','get_supplier_information']),
        ...mapMutations(['mutate_image_id']),
        update_stocker_function(item){
            this.update_product(item)

        },
        update_stocks(item){
            this.update_stocks_item = item
            this.dialog_update_stocks = true

        },
        update_product (item){
            var payload = item


           
           
            
            axios.put(`${this.global_hostname}/api/Product/${payload.id}/`,payload,this.config)
            .then(()=> {    
                    this.$q.notify({ //put dollor sign(q)
                         message: `Successfully Save!`,
                         timeout: 3000, // in milliseconds; 0 means no timeout
                        color: 'green',
                        textColor: 'white', // if default 'white' doesn't fit
                        icon: 'check', //or  avatar: 'statics/boy-avatar.png',
                        position: 'top-right', // 'top', 'left', 'bottom-left' etc.
                    })
                    this.dialog_update_stocks = false
                    this.mutate_image_id(0)
                    this.get_supplier_information()
                    
            })
            .catch(err => {
                console.log(err); 
                this.$q.notify({ //put dollor sign(q)
                     message: `Error !`,
                     timeout: 3000, // in milliseconds; 0 means no timeout
                    color: 'red',
                    textColor: 'white', // if default 'white' doesn't fit
                    icon: 'error', //or  avatar: 'statics/boy-avatar.png',
                    position: 'top-right', // 'top', 'left', 'bottom-left' etc.
                })
                
            })
        },
        event_choose_supplier(supplier,productname,unit,unitCost ){
                    this.model_sup = supplier
                    this.model_pname = productname
                    this.model_uname = unit
                    this.model_psname = unitCost
                    
            
        },
        edit_info(item){
              this.dialog_edit_product = true
              this.product_object_edit = item

        },
        delete_info(id){
                
                this.$q.dialog({
                    title: 'Confirm',
                    message: 'Would you like to delete?',
                    cancel: true,
                    persistent: true
                    }).onOk(() => {
                        axios.delete(`${this.global_hostname}/api/ProductCategory/${id}/`,this.config)
                        .then(res => {
                            console.log(res)
                             this.$q.notify({ //put dollor sign(q)
                            message: `Successfully Delete!`,
                            timeout: 3000, // in milliseconds; 0 means no timeout
                            color: 'green',
                            textColor: 'white', // if default 'white' doesn't fit
                            icon: 'check', //or  avatar: 'statics/boy-avatar.png',
                            position: 'top', // 'top', 'left', 'bottom-left' etc.
                             })
                this.btnupdate = false
                this.get_supplier_information()
                        })
                        .catch(err => {
                            console.log(err); 
                        })
                    }).onOk(() => {
                     }).onCancel(() => {
                     }).onDismiss(() => {
                })
                
        },
        update_info(title,id){
            this.btnupdate = false
            var payload = {
                "title": title,
            }
            axios.put(`${this.global_hostname}/api/ProductCategory/${id}/`,payload,this.config)
            .then(res => {
                console.log(res)
                this.$q.notify({ //put dollor sign(q)
                     message: `Successfully Updated!`,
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
            })

        },
        remove_item(id){
               
                this.$q.dialog({
                    title: 'Confirm',
                    message: 'Would you like to delete the item?',
                    cancel: true,
                    persistent: true
                    }).onOk(() => {

                                axios.delete(`${this.global_hostname}/api/Product/${id}/`,this.config)
                                .then(res => {
                                    console.log(res)
                                      this.$q.notify({ //put dollor sign(q)
                                        message: `Successfully Save!`,
                                        timeout: 3000, // in milliseconds; 0 means no timeout
                                        color: 'primary',
                                        textColor: 'white', // if default 'white' doesn't fit
                                        icon: 'check', //or  avatar: 'statics/boy-avatar.png',
                                        position: 'top', // 'top', 'left', 'bottom-left' etc.
                                    })
                        

                                    this.get_supplier_information()
                                })
                                .catch(err => {
                                    console.error(err); 
                                      this.$q.notify({ //put dollor sign(q)
                             message: `Error!`,
                             timeout: 3000, // in milliseconds; 0 means no timeout
                            color: 'red',
                            textColor: 'white', // if default 'white' doesn't fit
                            icon: 'check', //or  avatar: 'statics/boy-avatar.png',
                            position: 'top', // 'top', 'left', 'bottom-left' etc.
                        })
                        

                                })
                    }).onOk(() => {
                     }).onCancel(() => {
                     }).onDismiss(() => {
                })
                
        },
        edit_item(id){
            console.log(id)

        },
        addItem(categoryId){
            if (this.model_sup.length <= 0) {
                alert('Please browse from supplier')
                return
            }
             if (this.model_pname.length <= 0) {
                alert('Please browse from supplier')
                return
            }
            if (this.model_psname.length <= 0) {
                alert('Please browse from supplier')
                return
            }
            if (this.model_sname.length <= 0) {
                alert('Please enter amount of surcharge')
                return
            }
            if (this.model_stocks.length <= 0) {
                alert('Please enter stocks')
                return
            }
                    var payload =  {
                        
                        "productCategory": `${this.global_hostname}/api/ProductCategory/${categoryId}/`,
                        "supplierName" : this.model_sup,
                        "unit" : this.model_uname,
                       "image": this.global_image_id ,
                        "productName": this.model_pname,
                        "supplierPrice":this.model_psname,
                        "surcharge": this.model_sname,
                        "stocks": this.model_stocks,
                        
                    }
                
                    axios.post(`${this.global_hostname}/api/Product/`,payload,this.config)
                    .then(res => {
                        console.log(res)
                        this.$q.notify({ //put dollor sign(q)
                             message: `Successfully Save!`,
                             timeout: 3000, // in milliseconds; 0 means no timeout
                            color: 'primary',
                            textColor: 'white', // if default 'white' doesn't fit
                            icon: 'check', //or  avatar: 'statics/boy-avatar.png',
                            position: 'top', // 'top', 'left', 'bottom-left' etc.
                        })
                        this.mutate_image_id(0)
                        this.get_supplier_information()
                    })
                    .catch(err => {
                        console.error(err); 
                    })
                    
        },
        
        save_supplier(){
           
                 var data = this.model_category
                
                    this.save_category(data)
            
            
            
            
        },
         save_category(item) {
             
            if (item.length <= 0) {
                alert("Please Enter new Category!");
                return;
            }
            var payload = {
                title: item
            }
      axios
        .post(`${this.global_hostname}/api/ProductCategory/`,payload,this.config)
        .then((res) => {
          console.log(res)
          this.$q.notify({
            //put dollor sign(q)
            message: `Successfully Save!`,
            timeout: 3000, // in milliseconds; 0 means no timeout
            color: "primary",
            textColor: "white", // if default 'white' doesn't fit
            icon: "check", //or  avatar: 'statics/boy-avatar.png',
            position: "bottom", // 'top', 'left', 'bottom-left' etc.
          });

    
          this.get_supplier_information();
          
        })
        .catch((err) => {
          console.log(err);
        });
    },
    }

}
</script>
<style lang="scss" >
</style>