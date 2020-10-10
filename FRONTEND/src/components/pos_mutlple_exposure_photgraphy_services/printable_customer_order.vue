<template>

     <div class="print_supply" style="font-family: 'Montserrat', sans-serif;">
         <table style="width: 150px; font-family: 'Montserrat', sans-serif; font-size:8px" >
            <tbody>
            <tr style="height: 17px;">
                <td style="height: 17px; width: 181px;">&nbsp;</td>
                <td style="height: 17px; width: 189px; text-align:center;margin:auto">
                    <img style="width:50px"  :src="companyInformation[0].image" alt="image" srcset=""/>
                </td>
            <td style="height: 17px; width: 157px;">&nbsp;</td>
            </tr>
            </tbody>
            </table >

             <table style="width: 150px; font-size:7px">
                    <tbody>
                        <tr>
                        <td style="width: 271px; text-align: center; font-weight: bold;">Multiple Exposure</td>
                        </tr>
                        <tr>
                        <td style="width: 271px; text-align: center;">&nbsp; Reciept</td>
                        </tr>

                    </tbody>
            </table>

            <table style="width: 150px; font-family: 'Montserrat', sans-serif; font-size:8px" >
            <tbody>
                        
                    <tr>
                    <td style="width: 300px;">&nbsp; ID # : {{ reciept_id }}</td>
                    <td style="width: 300px; text-align:right">&nbsp; Prepared By : {{global_preparedby}}</td>
                    </tr>
                    <tr>
                    <td style="width: 300px;">&nbsp; Purchase</td>
                    <td style="width: 300px; text-align:right" >&nbsp; {{ new Date().toString().substr(0,21)}}</td>
                    </tr>
                    </tbody>
                    </table>
                    <table style="width: 150px; font-family: 'Montserrat', sans-serif; font-size:8px" >
                    <tbody>
                    <tr>
                            <td style="width:20px;">Qty </td>
                            <td style="width:20px;">Price </td>
                            <td style="width: 80px;">Description</td>
                            <td style="width: 30px; text-align:right">Total</td>
                            </tr>
                    

                    <tr v-for="(item,index) in customerOrder_for_reciept" :key="index">
                            <td style="width:20px;">&nbsp; {{ item.quantity }}</td>
                            <td style="width:20px;">&nbsp; {{ item.price }}</td>
                            <td style="width: 80px;">&nbsp; {{item.productName }} </td>
                            <td style="width: 30px; text-align:right">&#8369; {{ item.totalAmmount }}</td>
                        </tr>
                        <tr >
                            <td style="width:20px;">&nbsp; </td>
                            <td style="width:20px;">&nbsp; </td>
                            <td style="width: 180px; text-align:right">&nbsp; Subtotal : </td>
                            
                            <td style="width: 50px; text-align:right">&#8369; <strong>{{ subtotal }}</strong></td>
                        </tr>
                    
            </tbody>   

</table>

<table style="width: 150px; font-size:7px">
<tbody>
<tr>
<td style="width: 271px; text-align: center; font-weight: bold;">Thank you!</td>
</tr>
<tr>
<td style="width: 271px; text-align: center;">&nbsp; Terms and Condition</td>
</tr>
<tr>
<td style="width: 271px; text-align: left;">1. At least 60% is required to process the order.</td>
</tr>
<tr>
<td style="width: 271px; text-align: left;">2. Unclaimed jobs beyond 60 days shall be disposed and deposits made shall be forfeited in favor of the company.</td>
</tr>
<tr>
<td style="width: 271px; text-align: left;">3. The company shall not be liable for loses due to fortuitous event and/or acts of god.</td>
</tr>
</tbody>
</table>


     </div>
</template>
<script>
import { mapState } from 'vuex';


export default {
    name: "printable",
    data() {
        return {
           
        }   
    },
    computed: {
        ...mapState([
            'global_hostname',
            'customerOrder_for_reciept',
            'customer_subtotal_order',
            'global_preparedby',
            'reciept_id',
            'companyInformation'
        ])
        ,
        subtotal() {
            var total = 0
            var data =  this.customerOrder_for_reciept
            data.forEach(element => {
                total = total + parseFloat(element.totalAmmount)
            });
            return total
        }
        
    },
    
}
</script>
<style lang="scss" >
.print_supply{
     display: none;
}
@media print {
    .print{
            font-family: 'Montserrat', sans-serif;
    }
     
}
</style>